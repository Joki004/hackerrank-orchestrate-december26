"""Thin wrapper around google-genai that records token usage for every call."""
import threading
import time

from dotenv import load_dotenv
from google import genai
from google.genai import errors

from agent.config import ENV_FILE, MODEL_ID, PRICE_CACHED_INPUT, PRICE_INPUT, PRICE_OUTPUT

MAX_RETRIES = 3

load_dotenv(ENV_FILE)
# One client for the whole run: a temporary client is closed before the request is sent.
_client = genai.Client()
_usage = []
_thread = threading.local()  # one case runs per thread


def generate(contents, config=None):
    """Call the model, retrying on 429/5xx, and return the raw response."""
    for attempt in range(MAX_RETRIES + 1):
        try:
            response = _client.models.generate_content(
                model=MODEL_ID, contents=contents, config=config
            )
        except errors.APIError as error:
            retryable = error.code == 429 or 500 <= error.code < 600
            if not retryable or attempt == MAX_RETRIES:
                raise
            time.sleep(2 ** attempt)  # 1s, 2s, 4s
        else:
            _record(response.usage_metadata)
            return response


def usage_summary():
    """One dict per successful call, with its estimated cost. Thinking is billed as output."""
    return [_with_cost(entry) for entry in _usage]


def _with_cost(entry):
    uncached = entry["input_tokens"] - entry["cached_tokens"]
    cost = (uncached * PRICE_INPUT + entry["cached_tokens"] * PRICE_CACHED_INPUT
            + (entry["output_tokens"] + entry["thinking_tokens"]) * PRICE_OUTPUT) / 1_000_000
    return {**entry, "cost_usd": round(cost, 6)}


def start_thread_usage():
    """Start collecting this thread's calls (used for per-case token counts)."""
    _thread.usage = []


def thread_usage():
    return [_with_cost(entry) for entry in getattr(_thread, "usage", [])]


def _record(metadata):
    entry = (
        {
            "model": MODEL_ID,
            "input_tokens": getattr(metadata, "prompt_token_count", None) or 0,
            "cached_tokens": getattr(metadata, "cached_content_token_count", None) or 0,  # part of input
            "output_tokens": getattr(metadata, "candidates_token_count", None) or 0,
            "thinking_tokens": getattr(metadata, "thoughts_token_count", None) or 0,
        }
    )
    _usage.append(entry)
    if hasattr(_thread, "usage"):
        _thread.usage.append(entry)

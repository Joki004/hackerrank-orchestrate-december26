"""Shared settings for the agent."""
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]

MODEL_ID = "gemini-3.5-flash-lite"
# USD per million tokens. Thinking tokens are billed as output.
PRICE_INPUT = 0.30
PRICE_CACHED_INPUT = 0.03
PRICE_OUTPUT = 2.50
ENV_FILE = CODE / ".env"
MEDIA_CACHE = CODE / "cache" / "media"
MAX_ROUNDS = 8
DEPARTURE = "Departs from the recommendation because"
SUBMIT_FROM = 6  # from this round only submit_plan is allowed, leaving turns to fix errors
TRACES = CODE / "traces"

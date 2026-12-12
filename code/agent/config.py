"""Shared settings for the agent."""
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]

MODEL_ID = "gemini-3.5-flash-lite"
ENV_FILE = CODE / ".env"
MEDIA_CACHE = CODE / "cache" / "media"
MAX_ROUNDS = 8
DEPARTURE = "Departs from the recommendation because"
SUBMIT_FROM = 6  # from this round only submit_plan is allowed, leaving turns to fix errors
TRACES = CODE / "traces"

"""describe_media: a factual description of one ad image or video, cached per file."""
import json

from google.genai import types

from agent import llm
from agent.config import MEDIA_CACHE, MODEL_ID
from agent.tools.db import DATASET

MEDIA_ROOT = DATASET / "media"
MIME_TYPES = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".mp4": "video/mp4"}

RULES = (
    "Report only what is visible or audible in the file. Do not guess intent, audience "
    "response or performance. Use null when something is absent."
)
TEXT_RULE = (
    "Copy every visible text verbatim, including small print, store names, addresses and prices."
)
IMAGE_PROMPT = f"""Describe this ad image factually. {RULES} {TEXT_RULE}
Return one JSON object with these keys:
"framing": "close-up", "lifestyle" or "product-only",
"composition": how the frame is laid out,
"on_screen_text": a list of {{"text": verbatim, "position": "top", "middle" or "bottom",
"from_top_pct": approximate distance from the top edge, 0-100}},
"people": who is visible and what they are doing,
"product": the visible product or service,
"background": the setting,
"dominant_colours": a list,
"cta": the call to action, verbatim."""
VIDEO_PROMPT = f"""Describe this ad video factually, with its sound. {RULES} {TEXT_RULE}
"on_screen_text" holds only text shown in the picture, including burned-in captions; speech,
music and sound effects go in "audio".
Cover the first 6 seconds in steps of at most 2 seconds, then one step per scene.
Return one JSON object with these keys:
"duration": mm:ss,
"timeline": a list of steps, each {{"start": mm:ss, "end": mm:ss,
"framing": shot type and composition, "on_screen": what is shown,
"on_screen_text": list of text, verbatim,
"audio": {{"voiceover": the spoken words verbatim, "other": music or sound effects}}}},
"understandable_without_sound": {{"answer": true or false,
"reason": which parts of the message the picture and text do or do not carry}},
"product_first_appears": {{"time": mm:ss, "what": text}},
"offer_first_appears": {{"time": mm:ss, "what": the price, discount, reward or deal, verbatim}},
"cta_first_appears": {{"time": mm:ss, "what": the call to action, verbatim}}."""


def describe_media(media_path):
    """Describe `media/<brand>/<file>`. Returns {"error", "hint"} instead of raising."""
    try:
        path = (DATASET / media_path).resolve()
        if not path.is_relative_to(MEDIA_ROOT) or not path.is_file():
            return _error(
                f"no media file at {media_path!r}",
                "Pass the ad's media path, e.g. media/<brand>/<file name>.",
            )
        mime_type = MIME_TYPES.get(path.suffix.lower())
        if mime_type is None:
            return _error(f"unsupported file type {path.suffix!r}", "Use a jpg, png or mp4 file.")

        cached = cache_file(path)
        if cached.is_file():
            return json.loads(cached.read_text(encoding="utf-8"))

        result = {
            "media_path": path.relative_to(DATASET).as_posix(),
            "media_type": mime_type.split("/")[0],
            "model": MODEL_ID,
            "description": _ask_model(path, mime_type),
        }
        MEDIA_CACHE.mkdir(parents=True, exist_ok=True)
        cached.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        return result
    except Exception as error:  # a tool must report failures to the agent, not crash it
        return _error(
            f"{type(error).__name__}: {error}",
            "Try once more; otherwise decide without this creative and say it was not inspected.",
        )


def cache_file(path):
    return MEDIA_CACHE / f"{path.name}.json"


def _ask_model(path, mime_type):
    prompt = VIDEO_PROMPT if mime_type.startswith("video/") else IMAGE_PROMPT
    response = llm.generate(
        [types.Part.from_bytes(data=path.read_bytes(), mime_type=mime_type), prompt],
        config=types.GenerateContentConfig(response_mime_type="application/json", temperature=0),
    )
    description = json.loads(response.text)
    if not isinstance(description, dict):
        raise ValueError("the model did not return a JSON object")
    return description


def _error(message, hint):
    return {"error": message, "hint": hint}

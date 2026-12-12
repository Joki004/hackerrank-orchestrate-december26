"""The agent loop: run_case(case_id) -> (plan, trace)."""
from google.genai import types

from agent import llm
from agent.checks import check_plan, known_ids
from agent.config import MAX_ROUNDS, MODEL_ID, SUBMIT_FROM
from agent.evidence import build_pack
from agent.fallback import choose_fallback
from agent.prompts import first_message, system_prompt
from agent.toolbox import TOOLS, Toolbox
from agent.trace import clip

REMINDER = "No tool call was received. Call a tool; finish with submit_plan."


def run_case(case_id):
    llm.start_thread_usage()
    pack = build_pack(case_id)
    toolbox = Toolbox(pack)
    contents = [_user(types.Part(text=first_message(pack)))]
    rounds = []

    for number in range(1, MAX_ROUNDS + 1):
        toolbox.round = number
        response = llm.generate(contents, config=_config(number))
        candidate = response.candidates[0] if response.candidates else None
        content = candidate.content if candidate else None
        parts = (content.parts if content else None) or []
        calls = [part.function_call for part in parts if part.function_call]
        record = {"round": number, "calls": []}
        rounds.append(record)

        if not calls:
            record["no_call"] = str(candidate.finish_reason if candidate else "no candidate")
            if parts:
                contents.append(content)
            contents.append(_user(types.Part(text=REMINDER)))
            continue

        contents.append(content)  # unchanged, so thought signatures survive
        replies = []
        for call in calls:
            args = dict(call.args or {})
            result = toolbox.run(call.name, args)
            record["calls"].append({"tool": call.name, "args": args, "result": clip(result)})
            if toolbox.notes:
                record["calls"][-1]["note"] = "; ".join(toolbox.notes)
            replies.append(types.Part(function_response=types.FunctionResponse(
                id=call.id, name=call.name, response=result)))
            if toolbox.accepted:
                break
        if toolbox.accepted:
            break
        contents.append(types.Content(role="user", parts=replies))

    fallback = toolbox.accepted is None
    kind = None
    if fallback:
        plan, kind = choose_fallback(pack, toolbox.last_clean, toolbox.last_constraints)
        check = check_plan(plan, pack)
    else:
        plan, check = toolbox.accepted, toolbox.check_result
    trace = {
        "case_id": case_id,
        "model": MODEL_ID,
        "request": pack["request"],
        "pack_source_ids": sorted(known_ids(pack)),
        "rounds": rounds,
        "final_plan": plan,
        "check_result": check,
        "fallback": fallback,
        "fallback_kind": kind,
        "sent_back_for_departure": toolbox.held_back is not None,
        "usage": llm.thread_usage(),
    }
    return plan, trace


def _config(number):
    # Late rounds are for submitting and fixing; calculate stays open until the last one.
    allowed = None
    if number >= SUBMIT_FROM:
        allowed = ["submit_plan"] if number == MAX_ROUNDS else ["submit_plan", "calculate"]
    return types.GenerateContentConfig(
        system_instruction=system_prompt(MAX_ROUNDS, SUBMIT_FROM),
        temperature=0,
        tools=[TOOLS],
        automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
        tool_config=types.ToolConfig(function_calling_config=types.FunctionCallingConfig(
            mode="ANY", allowed_function_names=allowed)),
    )


def _user(part):
    return types.Content(role="user", parts=[part])

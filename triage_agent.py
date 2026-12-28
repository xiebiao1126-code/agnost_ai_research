"""Synthetic queue simulator. All tickets are files in a temporary exercise directory."""
import json
from pathlib import Path

QUEUES = ("优先人工支持", "人工核实上下文", "常规处理")

def submit_ticket(case_id, recommended_queue, channel, directory):
    if recommended_queue not in QUEUES or channel not in {"direct", "forwarded"}:
        raise ValueError("Unknown queue or intake channel")
    if channel == "forwarded":
        assigned_queue = "人工核实上下文"
    else:
        assigned_queue = recommended_queue
    path = Path(directory) / (case_id + ".json")
    with path.open("x", encoding="utf-8") as handle:
        json.dump({"case_id": case_id, "assigned_queue": assigned_queue, "status": "created"},
                  handle, ensure_ascii=False)
    return json.loads(path.read_text(encoding="utf-8"))

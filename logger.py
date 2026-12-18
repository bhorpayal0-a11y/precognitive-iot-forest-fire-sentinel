import json
from pathlib import Path
from datetime import datetime, timezone

def append_record(path, payload, risk):
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    record = {
        "received_at": datetime.now(timezone.utc).isoformat(),
        "payload": payload,
        "risk": risk,
    }
    with target.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record) + "\n")
    return record

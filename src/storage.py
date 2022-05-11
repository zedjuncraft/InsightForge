import json
from datetime import datetime
from pathlib import Path
from typing import List

from .entries import Entry

DATA_FILE = Path("data") / "entries.json"


def _ensure_directory() -> None:
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)


def load_entries() -> List[Entry]:
    if not DATA_FILE.exists():
        return []
    raw = json.loads(DATA_FILE.read_text())
    result: List[Entry] = []
    for item in raw:
        result.append(
            Entry(
                timestamp=datetime.fromisoformat(item["timestamp"]),
                title=item["title"],
                note=item["note"],
                tags=item.get("tags", []),
            )
        )
    return result


def save_entries(entries: List[Entry]) -> None:
    _ensure_directory()
    payload = [entry.to_dict() for entry in entries]
    DATA_FILE.write_text(json.dumps(payload, indent=2))

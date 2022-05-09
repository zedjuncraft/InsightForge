from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict

@dataclass
class Entry:
    timestamp: datetime
    title: str
    note: str
    tags: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict:
        """Return a json-friendly mapping so the CLI can dump entries."""
        return {
            "timestamp": self.timestamp.isoformat(),
            "title": self.title,
            "note": self.note,
            "tags": self.tags,
        }

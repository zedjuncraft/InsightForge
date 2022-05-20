from datetime import datetime

from src.entries import Entry


def test_entry_to_dict_roundtrip():
    entry = Entry(timestamp=datetime(2022, 5, 1, 9, 15, 42), title="Test", note="Keep it short", tags=["early"])
    payload = entry.to_dict()
    assert payload["title"] == "Test"
    assert payload["tags"] == ["early"]
    assert payload["timestamp"].startswith("2022-05-01T09:15")

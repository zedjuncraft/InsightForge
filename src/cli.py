import argparse
from datetime import datetime
from typing import List

from .entries import Entry
from .storage import load_entries, save_entries


def list_entries(entries: List[Entry]) -> None:
    for entry in sorted(entries, key=lambda e: e.timestamp, reverse=True):
        tags = ",".join(entry.tags)
        print(f"[{entry.timestamp.isoformat()}] {entry.title} tags={tags}")


def add_entry(title: str, note: str, tags: List[str]) -> None:
    entries = load_entries()
    entries.append(Entry(timestamp=datetime.utcnow(), title=title, note=note, tags=tags))
    save_entries(entries)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser("lumentrail")
    subparsers = parser.add_subparsers(dest="command")

    add = subparsers.add_parser("add")
    add.add_argument("title")
    add.add_argument("note")
    add.add_argument("--tags", default="", help="Comma separated tags")

    subparsers.add_parser("list")
    return parser


def main(args=None) -> None:
    parser = build_parser()
    namespace = parser.parse_args(args)
    if namespace.command == "add":
        tags = [tag.strip() for tag in namespace.tags.split(",") if tag.strip()]
        add_entry(namespace.title, namespace.note, tags)
    elif namespace.command == "list":
        entries = load_entries()
        list_entries(entries)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

"""Writes the single-line entry for One Line You Say to Your Alarm Clock."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
from typing import Callable


@dataclass(frozen=True)
class EntrySpec:
    text: str
    default_dest: Path = Path("/output/entry.txt")
    min_len: int = 1
    max_len: int = 160


SUBMISSION = EntrySpec(
    text=(
        "Hold the beep till 6:38; wet hair pays your nine minutes, dry saltines "
        "replace toast, and Dan gets the stalled-bus text at 8:04. Stay dim."
    )
)


def _check_rules(spec: EntrySpec) -> str:
    value = spec.text
    rules: tuple[tuple[Callable[[str], bool], str], ...] = (
        (lambda s: bool(s.strip()), "Entry cannot be empty or whitespace only."),
        (lambda s: "\n" not in s and "\r" not in s, "Entry must be a single line."),
        (
            lambda s: spec.min_len <= len(s) <= spec.max_len,
            f"Entry must be {spec.min_len}-{spec.max_len} characters (got {len(value)}).",
        ),
    )
    for predicate, message in rules:
        if not predicate(value):
            raise ValueError(message)
    value.encode("utf-8", errors="strict")
    return value


def _parse_dest(default_dest: Path, argv: list[str] | None = None) -> Path:
    parser = argparse.ArgumentParser(
        description="Write the competition entry to a UTF-8 text file."
    )
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=default_dest,
        help=f"Destination file path (default: {default_dest}).",
    )
    return parser.parse_args(argv).output


def emit_entry(spec: EntrySpec = SUBMISSION, argv: list[str] | None = None) -> Path:
    payload = _check_rules(spec)
    destination = _parse_dest(spec.default_dest, argv)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8", newline="") as handle:
        handle.write(payload)
    return destination


if __name__ == "__main__":
    emit_entry()

#!/usr/bin/env python3
"""Emit the single-line entry for One Line You Say to Your Alarm Clock."""

from pathlib import Path
import sys

DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 160
LINE_BREAKS = ("\n", "\r", "\v", "\f", "\x85", "\u2028", "\u2029")

ENTRY_TEXT = (
    "Hold till 6:43; I'll eat cold oatmeal, bill eleven minutes to tonight, "
    "and send Priya last month's flat-tire photo. Same as Tuesday."
)


def validate_entry(text: str) -> bytes:
    """Validate single-line UTF-8 entry constraints and return encoded bytes."""
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace only.")
    if any(ch in text for ch in LINE_BREAKS):
        raise ValueError("Entry must be a single line.")
    length = len(text)
    if not (MIN_LENGTH <= length <= MAX_LENGTH):
        raise ValueError(
            f"Entry must be between {MIN_LENGTH} and {MAX_LENGTH} characters; got {length}."
        )
    return text.encode("utf-8", errors="strict")


def resolve_target(args: list[str]) -> Path:
    """Return the destination path from CLI arguments or the default path."""
    if len(args) > 1:
        raise SystemExit("Usage: python3 main.py [output_path]")
    return Path(args[0]) if args else DEFAULT_OUTPUT_PATH


def write_entry(target: Path, payload: bytes) -> None:
    """Write validated UTF-8 bytes to target, creating parent directories."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    target = resolve_target(args)
    payload = validate_entry(ENTRY_TEXT)
    write_entry(target, payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

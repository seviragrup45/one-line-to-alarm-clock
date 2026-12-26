"""Generate the competition entry for One Line You Say to Your Alarm Clock."""

from pathlib import Path
import sys

DEFAULT_OUTPUT = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 160

ENTRY_TEXT = (
    "Quiet till 6:47; no shower saves fourteen minutes, your snooze takes nine, "
    "so I'm at Priya's 8:15 five early in yesterday's blazer. Stop blinking."
)


def validate_entry(text: str) -> str:
    """Validate that the entry is a single non-blank UTF-8 line of 1-160 chars."""
    if not isinstance(text, str):
        raise ValueError("Entry must be a string.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line with no newline characters.")
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace only.")
    length = len(text)
    if not (MIN_CHARS <= length <= MAX_CHARS):
        raise ValueError(
            f"Entry length must be between {MIN_CHARS} and {MAX_CHARS} characters (got {length})."
        )
    text.encode("utf-8")
    return text


def resolve_output_path(argv: list[str]) -> Path:
    """Return the destination path from argv or fall back to the default."""
    if len(argv) > 2:
        raise SystemExit(f"Usage: {argv[0]} [output_path]")
    if len(argv) == 2:
        return Path(argv[1])
    return DEFAULT_OUTPUT


def main(argv: list[str] | None = None) -> int:
    args = sys.argv if argv is None else argv
    output_path = resolve_output_path(args)
    entry = validate_entry(ENTRY_TEXT)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

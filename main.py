#!/usr/bin/env python3
"""Write the coffee machine's Monday excuse line to /output/entry.txt."""

from pathlib import Path
import sys

ENTRY_LINE = "I'm not slow; I'm giving your Monday a soft launch, one reluctant drip at a time."
DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry_line(line: str) -> None:
    """Fail fast if the line breaks the bounty's output contract."""
    length = len(line)
    assert 1 <= length <= 160, f"entry line must be 1-160 characters, got {length}"
    assert line.splitlines() == [line], "entry line must be exactly one line"
    assert line.strip() == line, "entry line must not have outer whitespace"


def main() -> None:
    output_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUTPUT_PATH
    validate_entry_line(ENTRY_LINE)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

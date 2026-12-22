"""One line spoken by the Christmas tree on Christmas morning."""

import os
from pathlib import Path

LINE = (
    "Since December 1st I've held your glass pickle, blinked under the "
    "lights, and kept the crooked star from falling—it's Christmas "
    "morning now; unwrap me some water."
)


def validate(line: str) -> None:
    """Enforce the gate: one non-blank line of 1-200 characters."""
    assert 1 <= len(line) <= 200, len(line)
    assert line.strip() == line and "\n" not in line


def main() -> None:
    validate(LINE)
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

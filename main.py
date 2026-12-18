"""One Line: The Fridge at Midnight — make.fun entry.

Writes a single funny sentence (max 280 characters) to the output file.
"""

import os
from pathlib import Path

LINE = "I open the fridge at midnight like I'm investigating a crime, then quietly eat the evidence."


def output_path() -> Path:
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return Path(explicit)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"LINE must be 1-280 characters, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be a single line without newlines"
    assert LINE.strip(), "LINE must not be blank"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

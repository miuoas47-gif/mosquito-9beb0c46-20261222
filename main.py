#!/usr/bin/env python3
"""Write the mosquito's one line to the entry output file.

The line is fixed so every run produces byte-identical output. It is
spoken by the mosquito and names the time, a place in the room, and
where on the body it bit, all inside the 100-character limit.
"""

import os
from pathlib import Path

LINE = (
    "3:07 a.m. off the headboard: I bit your ankle, "
    "then applauded when you slapped your own face."
)


def main() -> None:
    text = LINE + "\n"
    assert len(text) <= 100, f"entry is {len(text)} characters, over the limit"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

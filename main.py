#!/usr/bin/env python3
"""Write the alarm clock's 5 a.m. text to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Morning! Your alarm here at 5 a.m.: I've cancelled your sleep "
    "membership and your refund will be issued entirely in toast."
)


def main() -> None:
    # Entry contract: one line, 1-140 characters, ending in a period.
    assert 1 <= len(LINE) <= 140
    assert LINE.endswith(".")
    assert "\n" not in LINE

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()

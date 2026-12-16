#!/usr/bin/env python3
"""Write the 3 AM text message from a fridge to its owner."""

import os
from pathlib import Path

ENTRY = (
    "It's 3am. You've opened me three times, taken nothing, "
    "and somehow I'm still the one who feels empty."
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

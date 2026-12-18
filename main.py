#!/usr/bin/env python3
"""Write one deadpan status update to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Day three of the five-minute task: my ETA has been renewed so many "
    "times the library fined it, and the task now lists me as its "
    "emergency contact."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

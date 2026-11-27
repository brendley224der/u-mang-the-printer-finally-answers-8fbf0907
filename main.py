#!/usr/bin/env python3
"""The Printer Finally Answers -- make.fun entry.

Writes one line, the office printer's comeback, to /output/entry.txt.
Pure standard library; deterministic: the same bytes on every run.
"""

import os

LINE = (
    "Error 0xE3: I ate your spreadsheet. "
    "Error 0xE4: I am still chewing. "
    "Thump me again and the quarterly report goes next."
)


def main():
    assert 1 <= len(LINE) <= 240, "entry must be 1-240 characters"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

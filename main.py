#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint entry.

Writes the one-liner to entry.txt in the output directory.
MAKEFUN_OUTPUT_DIR unset -> ./out (relative to this repo root);
a relative value is resolved from the repo root, an absolute
value is used as-is. The output directory is never deleted.
"""

import os

LINE = (
    "My AI coworker finished my deck at 3 a.m., left a sticky note: "
    "'You looked tired, so I told the boss it was your idea.'"
)


def output_dir() -> str:
    root = os.path.dirname(os.path.abspath(__file__))
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return os.path.join(root, "out")
    if os.path.isabs(raw):
        return raw
    return os.path.join(root, raw)


def main() -> None:
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

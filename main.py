#!/usr/bin/env python3
"""The Agent's Uh-Oh entry: writes the one word to /output/entry.txt."""

import os

LINE = "Recalculating"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

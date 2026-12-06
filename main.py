#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase -- entry program.

Writes a single one-line roast of a messy codebase to /output/entry.txt.
"""
import os

LINE = "The 900-line doEverything() holds 47 TODOs from 2019, and its only reviewer quit in 2021 — the function is now the senior engineer."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

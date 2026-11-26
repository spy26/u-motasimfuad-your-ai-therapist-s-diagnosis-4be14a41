#!/usr/bin/env python3
"""Your AI Therapist's Diagnosis — make.fun entry.

Writes one single-line diagnosis (98 characters, no trailing newline)
to entry.txt inside the output directory.
"""

import os

ENTRY = "Diagnosis: severe prompt injection \u2014 your mother is still writing your outputs thirty years later."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

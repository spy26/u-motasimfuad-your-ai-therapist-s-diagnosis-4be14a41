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
    # Final gate: the entry must satisfy the competition rules before
    # anything is written — at most 200 characters, exactly one line,
    # and not blank. A bad entry fails loudly instead of being submitted.
    if len(ENTRY) > 200:
        raise SystemExit(f"entry too long: {len(ENTRY)} characters (max 200)")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if not ENTRY.strip():
        raise SystemExit("entry must not be blank")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

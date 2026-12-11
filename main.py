#!/usr/bin/env python3
"""Write the one-line late excuse entry for the make.fun bounty."""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry I'm late: the turnstile counted my coat as a second passenger, "
    "then detained us both 11 minutes for fare evasion."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")

    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY:
        print("entry verification failed: content mismatch", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 200:
        print(f"entry verification failed: {len(written)} characters", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("entry verification failed: entry must be one line", file=sys.stderr)
        return 1
    if not written.strip():
        print("entry verification failed: entry is blank", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

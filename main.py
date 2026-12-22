#!/usr/bin/env python3
"""Write one original fictional Christmas gift tag to entry.txt.

The tag is deliberately specific: an ordinary set of boat keys becomes
urgent once the reader learns the marina has already mailed the receipt
to Mom, turning a present into a race to confess first.
"""
import os
from pathlib import Path

TAG = (
    "For Dad \u2014 boat keys inside. Tell Mom before the marina does; "
    "they mailed her the receipt yesterday."
)


def main() -> int:
    if not 1 <= len(TAG) <= 120:
        raise ValueError("gift tag must be between 1 and 120 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TAG, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

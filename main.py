#!/usr/bin/env python3
"""Overslept Excuse — write one funny one-line excuse for oversleeping."""

import os
from pathlib import Path

# Revised: the snooze/unemployment gag is reheated. Fresher turn — the
# alarm rang inside the dream, got snoozed there, so the sleeper wakes
# claiming legal innocence. Specific, self-incriminating, one breath.
LINE = (
    "Sorry — my alarm went off inside my dream, so I snoozed it there "
    "and woke up legally innocent."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

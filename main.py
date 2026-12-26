#!/usr/bin/env python3
# Twelve Percent, Zero Respect: the battery explains its final surrender.
# Rebuilt entry program; it emits exactly one line of excuse.
import os
from pathlib import Path

LAST_WORDS = (
    "I died at 12% because you called it 'plenty,' opened the camera, "
    "then asked me to navigate home through the rain."
)


def file_the_report() -> Path:
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    report = folder / "entry.txt"
    report.write_text(LAST_WORDS + chr(10), encoding="utf-8")
    return report


if __name__ == "__main__":
    file_the_report()

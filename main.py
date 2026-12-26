"""Twelve Percent, Zero Respect - one line for make.fun."""

import os
from pathlib import Path

LINE = (
    "I died at 12% because you called it 'plenty,' opened the camera, "
    "then asked me to navigate home through the rain."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

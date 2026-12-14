"""The funniest excuse you overslept with (gate: at most 120 chars).

Emits entry.txt into MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
from pathlib import Path

EXCUSE = (
    "I set five alarms and slept through all of them, which frankly "
    "shows a level of commitment this job has never seen."
)


def emit() -> Path:
    if len(EXCUSE) > 120:
        raise ValueError(f"excuse too long: {len(EXCUSE)}")
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "entry.txt"
    path.write_text(EXCUSE, encoding="utf-8")
    return path


if __name__ == "__main__":
    print(emit())

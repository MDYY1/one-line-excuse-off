#!/usr/bin/env python3
"""The One-Line Excuse-Off: writes the excuse to /output/entry.txt."""
from pathlib import Path

EXCUSE = (
    "In my defense, staging was production too, and it was also the only backup."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
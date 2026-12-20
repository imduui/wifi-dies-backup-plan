#!/usr/bin/env python3
"""Write the one-sentence Wi-Fi backup plan to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "I check the fridge in case the Wi-Fi is hiding there, unplug the "
    "router like a hostage negotiator, and spend the reboot introducing "
    "myself to the people I live with."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

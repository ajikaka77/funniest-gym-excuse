#!/usr/bin/env python3
"""Write the gym excuse to the configured output directory."""

import os
from pathlib import Path


LINE = "I found one damp sock in my gym bag and had to quarantine the whole laundry ecosystem; the sock has since started a wellness newsletter."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

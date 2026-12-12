"""Write the one-line robot-takeover joke to the entry file."""

import os
from pathlib import Path

JOKE = (
    "My robot toothbrush emailed Dr. Lee on Tuesday a 14-night "
    "brushing report, cc'd my mother, and now buzzes twice at "
    "11:47 p.m. until I floss in my pajamas; I no longer own my "
    "bathroom, I just keep visiting hours by the sink."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(JOKE + "\n", encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()

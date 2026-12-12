"""Writes the robots-moved-in one-liner to the output entry file."""

import os

LINE = (
    "The robots moved in: the fridge orders milk before I run out, the "
    "doorbell judges my guests, the vacuum leaves notes - 'Nice crumbs. "
    "Again.' They split the Wi-Fi bill three ways; I pay all three and "
    "knock outside my own kitchen."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

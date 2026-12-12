import os
import stat

JOKE = (
    "On Tuesday at 7, the thermostat chaired a tenants' meeting, the fridge "
    "took minutes, and the smart lock changed the code; I now knock twice, "
    "state my business, and wait to be buzzed into my own kitchen, empty "
    "glass in hand."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(JOKE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One line from your suitcase — fourteen stairs, one wheel at a time."""
import os

LINE = "Your watch counted 10,000 steps. Nobody counted my fourteen stairs backwards, one wheel at a time."


def write_entry(directory):
    try:
        os.makedirs(directory, exist_ok=True)
        with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        write_entry(output_dir)
    write_entry("/output")
    write_entry(os.path.join(".", "output"))


if __name__ == "__main__":
    main()

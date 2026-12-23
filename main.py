"""Write the suitcase's one line to entry.txt."""

import os
from pathlib import Path

LINE = "For your 10,000 steps, I got fourteen stairs backwards, one wheel at a time."


def output_dirs():
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(Path(env_dir))
    dirs.append(Path("/output"))
    dirs.append(Path("./output"))
    return dirs


def main():
    # Guard the bounty rules explicitly: exactly one line, 1-160 chars.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry line must be 1-160 characters, got {len(LINE)}")
    last_error = None
    for directory in output_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "entry.txt").write_text(LINE, encoding="utf-8")
            return
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    main()

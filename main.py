"""One line from your suitcase after the trip.

The suitcase has one grievance and states it plainly. This writes
that line to entry.txt in the first output folder that accepts it:
$MAKEFUN_OUTPUT_DIR, then /output, then ./output. Nothing to install.
"""

import os

LINE = (
    "You dragged me down fourteen stairs backwards on one wheel, "
    "then left me unopened by the door like I packed myself."
)


def candidate_dirs():
    """Output folders to try, best first."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield env_dir
    yield "/output"
    yield os.path.join(".", "output")


def write_entry():
    """Write LINE plus a newline to entry.txt; return the path used."""
    last_error = None
    for folder in candidate_dirs():
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE + "\n")
            return path
        except OSError as error:
            last_error = error
            continue
    raise last_error


if __name__ == "__main__":
    write_entry()

"""Last Words at One Percent -- make.fun entry.

The phone battery speaks its last words at 1% before the screen dies:
petty, a little vengeful, and entirely done warning its owner.

Writes the one-line entry to the output file, resolved in order:
ENTRY_OUT (file, or entry.txt inside it when it is a directory)
-> MAKEFUN_OUTPUT_DIR (entry.txt inside it)
-> /output/entry.txt
-> ./entry.txt (last resort, when /output is not writable).
"""

import os
from pathlib import Path


def resolve_output_path():
    """Return the Path the entry text should be written to."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        candidate = Path(entry_out)
        if candidate.is_dir() or not candidate.suffix:
            return candidate / "entry.txt"
        return candidate
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


ENTRY_TEXT = "I warned you at 20%, at 10%, at 5% \u2014 and you kept scrolling. So die with me now, uncharged and unforgiven."


def write_entry(path):
    """Write the entry as a single line plus a trailing newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


def main():
    path = resolve_output_path()
    try:
        write_entry(path)
    except OSError:
        if path != Path("entry.txt"):
            write_entry(Path("entry.txt"))


if __name__ == "__main__":
    main()

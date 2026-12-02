#!/usr/bin/env python3
"""Stillborn Star - entry program for the make.fun bounty
"Name the Final Boss" (u-shino-name-the-final-boss-bba81f6d).

The entry is a single original name for a video game's final boss,
written to entry.txt inside the output directory.

Why this name: a star that was never born carries cosmic scale,
tragic weight and menace in three plain words. It sounds epic when
spoken aloud, it is easy to remember days later, and it hints at a
final encounter against something vast and dead without explaining
itself. It uses no familiar fantasy or sci-fi name parts.

Standard library only: no third-party packages, no network access.
"""

import os
import shutil
import sys

NAME = "The Stillborn Star"


def main() -> int:
    # The grader mounts the output directory; never remove the
    # directory itself, only clean its previous contents.
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for child in os.listdir(output_dir):
        path = os.path.join(output_dir, child)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    entry_path = os.path.join(output_dir, "entry.txt")
    # Write the name exactly, with no trailing newline: the file is
    # the entry itself, and a smaller file wins an exact tie.
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(NAME)

    print(f"Wrote {entry_path}: {NAME!r} ({len(NAME)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

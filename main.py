"""The Milk-Sea Crossing: a wordless rescue in one square frame.

A golden hamster in a wind-blown red scarf stands astride a croissant
far too large for it, treating the pastry as a raft. The raft floats
on a spilled puddle of milk spread across a warm wooden kitchen
counter, and the hamster paddles with a teaspoon, throwing up a crown
of white splash where the spoon bites the surface. Behind the hull,
a heroic wake of golden flakes marks the voyage so far.

The scene tells its story without a single letter: scale does the
joke (the croissant dwarfs its captain), the scarf and the wake sell
the adventure, and the jam jar, teacup, checked cloth and morning
window light keep everything cozy rather than perilous. It is a
rescue, a commute and a breakfast all at once.

The artwork ships as entry.png beside this file. This program copies
those bytes, unchanged, into the directory named by the
MAKEFUN_OUTPUT_DIR environment variable, falling back to the current
working directory when the variable is unset. Standard library only,
so the grader environment needs nothing beyond Python itself.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

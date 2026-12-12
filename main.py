#!/usr/bin/env python3
"""Write the router's one-line excuse to entry.txt in the output dir."""

import os
import sys

# The excuse, in the router's own voice: it did not fail, it was
# outnumbered -- 31 devices, a baby monitor and a neighbour's
# microwave staging a coup on channel 11 against a $29 router,
# whose only way to surrender is to blink.
LINE = (
    "I didn't drop you \u2014 31 devices, a baby monitor, and the "
    "neighbour's microwave staged a coup on channel 11; I, a $29 "
    "router, blinked twice and surrendered."
)


def output_dir(argv):
    """Resolve --output, else $MAKEFUN_OUTPUT_DIR, else /output."""
    if "--output" in argv:
        idx = argv.index("--output")
        if idx + 1 < len(argv):
            return argv[idx + 1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    out = output_dir(argv)
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

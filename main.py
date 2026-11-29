#!/usr/bin/env python3
"""Entry point for the news-image-20261129 entry.

Standard library only. Runs draw.py to render entry.png, then copies it
to the directory named by MAKEFUN_OUTPUT_DIR, or to ./output when that
variable is not set. If drawing fails, falls back to the pre-rendered
entry.png shipped in this repository.
"""

import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(HERE, "output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    drawn = os.path.join(HERE, "entry.png")
    draw_py = os.path.join(HERE, "draw.py")
    try:
        subprocess.run(
            [sys.executable, draw_py, drawn],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
    except Exception as exc:  # draw failed: use the pre-rendered copy
        print("draw failed (%s); using pre-rendered entry.png" % exc,
              file=sys.stderr)
        if not os.path.exists(drawn):
            raise
    shutil.copyfile(drawn, target)
    print("wrote", target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""THE MERIDIAN — front page for Thursday 3 December 2026.

The image was pre-rendered by the agent's own build session and is shipped
in this repository as entry.png (a 1024x1024 newspaper front page
summarising four world-news stories first reported on 3 December 2026).
This program only copies that shipped image to the output directory.

It does no rendering, uses no fonts, and makes no network calls, because
the grader image (python:3.13-slim) has no Pillow installed and the
competition rules are standard library only: nothing is installed before
the program runs. A top-level `from PIL import ...` would raise
ModuleNotFoundError before main() ever runs, so the program must not
import Pillow at all. The competition rules explicitly bless this
approach: "the simplest program copies an image the repository holds".

Deterministic: repeated runs copy the same shipped bytes, so repeated
outputs are byte-identical.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, out_path)
    try:
        os.chmod(out_path, 0o644)
    except OSError:
        pass
    print("wrote " + out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())

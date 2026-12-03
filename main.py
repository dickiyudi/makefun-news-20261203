"""Copy the bundled news image to the grader's output directory.

The entry image lives in this repository as entry.png: a front page that
sums up Thursday 3 December 2026 in six stories. The grader runs this
program with no network, the repository mounted read-only, and a writable
output directory named by MAKEFUN_OUTPUT_DIR.
"""

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(here / "entry.png", target)
    # The gate reads the file by its first bytes: refuse to report success
    # if what landed is not a whole PNG.
    if target.read_bytes()[:8] != b"\x89PNG\r\n\x1a\n":
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

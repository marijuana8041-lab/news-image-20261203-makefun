"""make.fun entry: Sum up 3 December's world news in one image.

Copies the entry image (an original illustration drawn for this
competition, held in this repository) to /output/entry.png.
Deterministic, standard library only, no network access.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    assert src.is_file(), "entry.png missing from repository"
    assert src.stat().st_size <= 1048576, "entry.png over the 1 MiB limit"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()

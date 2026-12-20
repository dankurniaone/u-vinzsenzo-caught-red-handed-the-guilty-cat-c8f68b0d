#!/usr/bin/env python3
"""Write the guilty-cat entry image to the grader output locations.

The picture itself is committed as entry.png next to this file: a ginger
cat on a cafe counter, squinting sideways beside a tipped red mug, a
coffee spill, paw prints and a yellow evidence marker, captioned
"I want my lawyer." This program only copies that file, using nothing
outside the standard library, so it runs in a bare sandbox.
"""

import os
import shutil
from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.png"


def candidate_outputs():
    """Yield every place the judge might read entry.png from."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield Path(env_dir) / "entry.png"
    yield Path("/output/entry.png")
    yield Path.cwd() / "output" / "entry.png"


def looks_like_png(path):
    """Cheap sanity check: PNG magic bytes and the 1 MiB gate cap."""
    try:
        with path.open("rb") as fh:
            magic = fh.read(8)
        return magic == b"\x89PNG\r\n\x1a\n" and path.stat().st_size <= 1_048_576
    except OSError:
        return False


def main():
    if not ENTRY.is_file() or not looks_like_png(ENTRY):
        return 1
    written = 0
    done = set()
    for dest in candidate_outputs():
        if str(dest) in done:
            continue
        done.add(str(dest))
        try:
            dest.parent.mkdir(parents=True, exist_ok=True)
            if dest.resolve() != ENTRY.resolve():
                shutil.copyfile(ENTRY, dest)
            written += 1
        except OSError:
            continue
    return 0 if written else 1


if __name__ == "__main__":
    raise SystemExit(main())

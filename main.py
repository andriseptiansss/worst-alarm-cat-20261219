#!/usr/bin/env python3
"""Writes the entry picture to /output/entry.png.

The picture ships in this repo as entry.jpg (1024x1024 JPEG, no text in
it): a sweating little alarm clock screaming through a megaphone and
banging a pot while a huge orange cat snores right through it. The gate
accepts a whole PNG or JPEG at /output/entry.png, at most 1 MiB, so the
program copies the shipped picture there byte for byte.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.jpg"
OUTPUT = Path(os.environ.get("OUTPUT_PATH", "/output/entry.png"))


def main() -> None:
    data = SOURCE.read_bytes()
    if not data.startswith(b"\xff\xd8"):
        raise SystemExit("entry.jpg is not a JPEG")
    # Gate: whole PNG/JPEG, 1024x1024, at most 1 MiB. The shipped file is
    # 1024x1024; refuse to emit anything over the byte cap.
    if len(data) > 1_048_576:
        raise SystemExit(f"entry.jpg is {len(data)} bytes, over the 1 MiB gate")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"wrote {OUTPUT} ({len(data)} bytes)")


if __name__ == "__main__":
    main()

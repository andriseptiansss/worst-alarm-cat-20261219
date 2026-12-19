"""Deliver the alarm-clock-and-cat artwork to the make.fun judge.

The finished picture travels with this repository as entry.jpg, a
1024 by 1024 JPEG.  The grader simply expects one image at
/output/entry.png, so this entrypoint copies the shipped artwork
there byte for byte and reports what it wrote.
"""

import os
import shutil
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(ROOT, "entry.jpg")
TARGET = "/output/entry.png"


MAX_BYTES = 1024 * 1024  # the gate refuses anything over 1 MiB
JPEG_MAGIC = b"\xff\xd8\xff"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def check_artwork(path: str) -> str | None:
    """Return a complaint about the artwork, or None when it is fine."""
    size = os.path.getsize(path)
    if size == 0:
        return "entry.jpg is empty, there is no picture to judge"
    if size > MAX_BYTES:
        return f"entry.jpg is {size} bytes, over the 1 MiB gate limit"
    with open(path, "rb") as handle:
        head = handle.read(8)
    if not (head.startswith(JPEG_MAGIC) or head.startswith(PNG_MAGIC)):
        return "entry.jpg is neither a JPEG nor a PNG image"
    return None


def deliver() -> int:
    if not os.path.isfile(SOURCE):
        print("entry.jpg is not sitting beside main.py", file=sys.stderr)
        return 1
    complaint = check_artwork(SOURCE)
    if complaint is not None:
        print(complaint, file=sys.stderr)
        return 1
    folder = os.path.dirname(TARGET)
    os.makedirs(folder, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print("entry.png ready:", os.path.getsize(TARGET), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(deliver())

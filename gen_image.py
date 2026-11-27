#!/usr/bin/env python3
"""Build-time tool: prepare entry.png from the generated master image.

This script is NOT run by the grader (main.py is the entrypoint); it
is the local step that produced the committed entry.png, kept here so
the build is reproducible:

1. Take the master front-page image (1600x1600 PNG, generated for
   this entry) as argv[1].
2. Resize it to 1024x1024 with Lanczos resampling.
3. Save as PNG, optimised; if that is still over the 1 MiB gate,
   save as JPEG quality 88 instead (the rules allow JPEG bytes under
   the name entry.png).
4. Print the final size and dimensions for the record.

Requires Pillow locally (pip install pillow). The submitted program
uses the standard library only.
"""

import os
import sys

MAX_BYTES = 1_048_576
TARGET = (1024, 1024)


def main():
    from PIL import Image

    if len(sys.argv) < 2:
        print("usage: gen_image.py <master.png> [output]", file=sys.stderr)
        return 2
    master = sys.argv[1]
    output = sys.argv[2] if len(sys.argv) > 2 else "entry.png"

    image = Image.open(master).convert("RGB")
    image = image.resize(TARGET, Image.LANCZOS)
    image.save(output, optimize=True)
    size = os.path.getsize(output)
    if size > MAX_BYTES:
        image.save(output, format="JPEG", quality=88, optimize=True)
        size = os.path.getsize(output)
    print(f"wrote {output} ({size} bytes, {TARGET[0]}x{TARGET[1]})")
    check = Image.open(output)
    assert check.size == TARGET, f"bad size after save: {check.size}"
    if size > MAX_BYTES:
        print(f"still over the 1 MiB cap: {size} bytes", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

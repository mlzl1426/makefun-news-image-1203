# Entry program: copies the front-page image beside this file to the
# output directory as entry.png. Standard library only; the image was
# drawn ahead of time by draw_entry.py from the data in stories.py.

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAX_BYTES = 1048576
MAX_DIM = 1024


def png_size(data):
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    src = HERE / "entry.png"
    data = src.read_bytes()
    size = png_size(data)
    if size is None:
        print("entry.png is not a PNG", file=sys.stderr)
    else:
        if len(data) > MAX_BYTES:
            print(f"entry.png is {len(data)} bytes (max {MAX_BYTES})", file=sys.stderr)
        if size[0] > MAX_DIM or size[1] > MAX_DIM:
            print(f"entry.png is {size[0]}x{size[1]} (max {MAX_DIM}x{MAX_DIM})", file=sys.stderr)
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()

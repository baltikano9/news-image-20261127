#!/usr/bin/env python3
"""Copy entry.png to the output directory (make.fun entrypoint).

Standard library only. Reads MAKEFUN_OUTPUT_DIR (default "out") and
copies the repository's entry.png there byte-for-byte as entry.png.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png not found next to main.py: " + src)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Byte-for-byte copy: the destination must match the source exactly.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("copy size mismatch: " + dst)
    print("wrote", dst)


if __name__ == "__main__":
    main()

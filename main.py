#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261128.

Copies the pre-rendered poster entry.png (shipped in this repository)
to the output directory as entry.png. Standard library only, no network,
fully deterministic: every run writes the same bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    # Sanity check: the copy must be byte-identical to the shipped image.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("entry.png copy size mismatch")


if __name__ == "__main__":
    main()

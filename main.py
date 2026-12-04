"""Entry for make.fun bounty 'Sum up 3 December's world news in one image'.

Writes the entry image to /output/entry.png. Deterministic by design:
it copies the bundled entry.png byte-for-byte, using only the standard
library, with no network access and no randomness, so two runs produce
identical bytes.
"""
import os
import shutil
import sys


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()

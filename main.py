#!/usr/bin/env python3
"""Deputized to escort Mrs. Alvarez's runaway cart.

Writes the one-line late-to-work excuse entry to /output/entry.txt.
"""
import os
import shutil

ENTRY = (
    "Sorry I'm late: Mrs. Alvarez's runaway shopping cart blocked station "
    "stairs, and staff deputized me as its official escort until security "
    "signed for custody."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

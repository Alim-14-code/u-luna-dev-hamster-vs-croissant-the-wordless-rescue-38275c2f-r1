#!/usr/bin/env python3
"""Heave-Ho: The Great Croissant Rescue — image exporter.

Copies entry.png (resolved relative to this file, not the cwd) to
/output/entry.png, falling back to ./output/entry.png beside main.py
if /output is not writable.
"""

import os
import shutil

# PNG file signature (8 bytes)
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    if not os.path.isfile(source):
        raise FileNotFoundError(f"source image not found: {source}")

    # Validate PNG magic bytes
    with open(source, "rb") as fh:
        header = fh.read(8)
    if header != PNG_MAGIC:
        raise ValueError(
            f"entry.png does not have PNG magic bytes — found {header!r}. "
            "Please provide a valid PNG file."
        )

    # Preferred destination: /output/entry.png
    dest = os.path.join(os.path.sep, "output", "entry.png")
    try:
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "wb") as probe:
            probe.write(b"")
    except OSError:
        # Fall back to ./output/entry.png relative to main.py
        dest = os.path.join(here, "output", "entry.png")
        os.makedirs(os.path.dirname(dest), exist_ok=True)

    size = os.path.getsize(source)
    shutil.copyfile(source, dest)

    print(f"Copied entry.png ({size} bytes) to {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

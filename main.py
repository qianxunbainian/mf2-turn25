#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes the entry line to /output/entry.txt (falling back to ./output/entry.txt
when /output is not writable). Deterministic: same bytes on every run.
"""

import os
import sys

LINE = (
    "Monday: spend the $25 on a squeegee ($9), bucket ($5), soap ($4) and "
    "towels ($7); offer every main-street shop a $15 window wash, do 8 a "
    "day for 6 days = $720; if shops refuse, wash house windows on the "
    "side streets at $25 each."
)


def validated_bytes() -> bytes:
    """Return the entry line as UTF-8 bytes, checked against the gate:
    1 to 240 characters, a single line, not only whitespace."""
    assert 1 <= len(LINE) <= 240, "entry must be 1-240 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.strip() == LINE and LINE.strip(), "entry must be non-blank"
    return LINE.encode("utf-8")


def write_entry(data: bytes) -> str:
    """Write data to /output/entry.txt, atomically; if /output is not
    writable, write ./output/entry.txt instead. Returns the path used."""
    for base in ("/output", "output"):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            tmp = path + ".tmp"
            with open(tmp, "wb") as fh:
                fh.write(data)
            os.replace(tmp, path)
            return path
        except OSError:
            continue
    raise OSError("no writable output directory")


def main() -> int:
    data = validated_bytes()
    path = write_entry(data)
    print(f"wrote {len(data)} bytes to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

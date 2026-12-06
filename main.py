"""The Worst Sentence in a Code Review.

Writes the single worst sentence someone could hear in a code review,
said as the line itself, to /output/entry.txt.

Gate: the file must be UTF-8 text of 1 to 280 characters, not only
white space. The program validates that itself and exits nonzero
rather than writing an invalid entry.
"""

import os
import sys

LINE = (
    "I traced the null pointer through seven files and it ends at a "
    "variable you named temp, which holds the entire billing system."
)


def main() -> int:
    if not 1 <= len(LINE) <= 280:
        print(f"entry is {len(LINE)} characters, outside the 1-280 gate",
              file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Verify the round trip: the file on disk must be exactly the line,
    # so a partial write or an encoding surprise fails loudly instead
    # of submitting a gate-invalid entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("written entry differs from the validated line",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

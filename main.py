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
    # The entry is one sentence on one line: a stray newline would
    # split it and fail the kit's single-line check.
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Atomic write: write to a temp file in the same directory, then
    # rename, so a crash or partial write can never leave a corrupt
    # entry.txt behind.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, path)
    # The grader reads /output as a different user, so the entry file
    # must be world-readable regardless of the shell umask: force 0644.
    os.chmod(path, 0o644)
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

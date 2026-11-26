"""One line: a funny excuse for missing a deadline.

Writes a single-line excuse to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR if set, otherwise /output). Stdlib only,
no network, deterministic: the exact same bytes on every run.
"""

import os
import sys

LINE = (
    "I finished it on time, then spent so long rewriting my "
    "sorry-I'm-late email that I missed the deadline anyway."
)


def main() -> int:
    # Validate before writing: non-empty, single line, 1-200 code points.
    if not LINE or not LINE.strip():
        print("error: line is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(LINE) > 200:
        print(f"error: line is {len(LINE)} chars, over the 200 limit",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

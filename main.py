#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line Only: The Late-for-Work Excuse Contest.

Writes a single late-for-work excuse line (1-120 characters) to
``<OUTPUT_DIR>/entry.txt`` (default ``/output``).
"""

import os
import sys

EXCUSE = (
    "The lift turned into an escape room on floor three, and I only got out "
    "after solving a riddle about my own badge."
)

MAX_CHARS = 120


def main() -> int:
    line = EXCUSE.strip()

    if not line:
        print("error: excuse line is blank", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: excuse line must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: excuse line is {len(line)} characters, "
            f"exceeding the {MAX_CHARS}-character limit",
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    os.chmod(output_dir, 0o755)  # makedirs mode is masked by umask; enforce it

    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(output_path, 0o644)

    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())

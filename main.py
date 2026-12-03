"""Entry program for make.fun's The Router's Alibi bounty.

Writes one comedic line in the WiFi router's own voice to
/output/entry.txt. The sealed gate requires UTF-8 text of 1 to 140
characters, not only whitespace.
"""

import os
import sys

LINE = (
    "Sorry, I panicked — everyone suddenly needed me at once, "
    "which is also my whole job."
)


def valid(text: str) -> bool:
    """One line, 1..140 chars, no embedded newline."""
    return 1 <= len(text) <= 140 and bool(text.strip()) and "\n" not in text


def main() -> int:
    if not valid(LINE):
        print("invalid line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

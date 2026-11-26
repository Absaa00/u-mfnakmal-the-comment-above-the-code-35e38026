#!/usr/bin/env python3
"""The Comment Above the Code — make.fun entry.

Writes one line, at most 200 characters, as if it were the comment a
developer left above fragile production code: funny because it is true.

Deterministic: the entry text is a fixed constant. No network, no
randomness, no clock, no environment input affects the output.
"""

import os

ENTRY = (
    "// Yes, the sleep(500) is the fix. "
    "No, nobody knows why. "
    "Remove it and every invoice prints twice."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit("entry must be 1-200 characters, got %d" % len(ENTRY))
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print("wrote %d characters to %s" % (len(ENTRY), out_path))


if __name__ == "__main__":
    main()

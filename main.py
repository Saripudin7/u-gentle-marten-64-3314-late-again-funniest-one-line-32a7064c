# SPDX-License-Identifier: MIT
"""Late Again: Funniest One-Line Excuse.

Writes a single original one-line excuse for being late to work to
``<output_dir>/entry.txt``.

The gate (RULES.txt) requires the file to be UTF-8 text of 1 to 159
characters, not only white space, and the task requires exactly one line.
This program is fully deterministic: the same entry is written on every
run, so repeated runs are byte-identical.

The output directory defaults to ``/output`` (the grader's sandbox path)
and can be overridden with the ``MAKEFUN_OUTPUT`` environment variable
for local testing.
"""

import os
import sys

# The entry: an original one-line excuse for being late to work.
# Premise chosen to dodge the field's usual suspects (alarm, traffic,
# dog): the houseplants have unionised and are holding the keys hostage.
ENTRY = (
    "Sorry I'm late \u2014 my houseplants unionised overnight "
    "and refused to release my keys until I watered them."
)

MAX_CHARS = 159


def validate_entry(text: str) -> None:
    """Enforce every rule the gate checks, plus the one-line task rule."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if len(text) < 1:
        raise ValueError("entry must be at least 1 character")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # No control characters: the entry is read aloud by the judge as-is,
    # so anything invisible would only be noise.
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must not contain control characters")
    # Round-trip through UTF-8: the gate reads the file as UTF-8 text.
    text.encode("utf-8")


def main() -> int:
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

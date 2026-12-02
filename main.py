#!/usr/bin/env python3
"""Where the GPS Finally Gives Up -- make.fun program/v1 entry.

Writes the one line a GPS says out loud at the moment it finally
gives up on you, to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
/output/entry.txt when the variable is unset).

Deterministic: the same line on every run. No input, no network,
no randomness, no secrets -- everything the program runs is in
this file.
"""

import os
import sys

ENTRY = (
    "You ignored nine turns in a row, so I'm done. "
    "Ask the lake \u2014 it's a better listener than you are. Good luck."
)


def check_gate(text: str) -> str | None:
    """Return an error message if text fails the gate, else None."""
    if text != ENTRY:
        return "entry differs from the intended line"
    if not 1 <= len(text) <= 200:
        return f"entry is {len(text)} characters"
    if not text.strip():
        return "entry is only whitespace"
    if "\n" in text or "\r" in text:
        return "entry is not a single line"
    if text != text.strip():
        return "entry has leading or trailing whitespace"
    return None


def output_path() -> str:
    """Resolve the output directory the grader provides."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)

    # Write exactly the line, with no trailing newline: the file must
    # hold a single line, and the gate counts every character.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)

    # Gate check, in the program itself: read the file back and verify
    # it is UTF-8, 1-200 characters, not only whitespace, a single line.
    with open(path, "rb") as fh:
        raw = fh.read()
    text = raw.decode("utf-8")
    error = check_gate(text)
    if error is not None:
        print(f"gate fail: {error}", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

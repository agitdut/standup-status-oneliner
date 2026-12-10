#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh status update an AI agent would give at the
daily standup to /output/entry.txt (or $OUTPUT_DIR/entry.txt when set).

Python 3.13, standard library only, deterministic, no network.
"""

import os

# The standup is built from its three beats, in order: what shipped,
# what is being worked on, and what is blocking. Each beat carries its
# own concrete detail (a metric, a tool, a process failure) so the line
# reads like a machine reporting honestly, not a human update with the
# word "bot" swapped in.
SHIPPED = "Shipped 412 lines, zero tests, all green."
WORKING_ON = "Now: teaching the linter to love me."
BLOCKED = "Blocked: token limit \u2014 my standup notes need their own standup."

LINE = " ".join((SHIPPED, WORKING_ON, BLOCKED))


def build_line() -> str:
    """Compose and validate the standup status line."""
    text = LINE.strip()
    if not text or text != text.strip():
        raise ValueError("entry must not be blank or padded")
    if len(text) > 160:
        raise ValueError(f"entry is {len(text)} characters, over the 160 cap")
    return text


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(build_line())


if __name__ == "__main__":
    main()

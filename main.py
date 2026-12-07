#!/usr/bin/env python3
"""make.fun entry: What You'd Do With Your Last $100.

Writes a single original line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Stdlib only.
"""
import os

TEXT = '$40 on a train ticket home, $35 on groceries for my wife, $25 on a notebook and pen — because the last hundred should feed the people I love and leave one page for the plan that earns the next hundred.'
MAX_CHARS = 280


def gate(text):
    """Check the entry line against the competition gate."""
    assert isinstance(text, str) and text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}"
    )


def emit(out_path):
    """Write the entry line to out_path."""
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


def confirm(out_path):
    """Read the file back and re-check it against the gate."""
    with open(out_path, encoding="utf-8") as fh:
        back = fh.read()
    assert back == TEXT, "written file does not match TEXT"
    gate(back)
    return back


if __name__ == "__main__":
    gate(TEXT)
    out = os.path.join(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    emit(out)
    confirm(out)
    print(f"wrote {out} ({len(TEXT)} chars, 1 line)")

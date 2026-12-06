#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest — gamble entry.

The parrot learned the snooze button's job, in the narrator's own voice,
and the household's second character keeps granting the extension. This
program writes that single excuse line to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 my parrot learned to say 'five more minutes' "
    "in my exact voice, and my wife kept agreeing with it."
)


def check_gate(text: str) -> None:
    """The sealed scorer's gate: UTF-8 text of 1 to 120 characters,
    not only white space, and this contest wants exactly one line."""
    assert 1 <= len(text) <= 120, f"entry is {len(text)} chars, gate is 1-120"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"


def main() -> None:
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY)} chars, gate OK)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes the single-line late-for-work excuse to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output).
"""
import os
import stat

ENTRY = "Sorry I'm late \u2014 my dog hid my left shoe, then sat on the right one and stared at me until I apologised to the dog."


def main() -> None:
    text = ENTRY
    # Gate: UTF-8 text of 1 to 120 characters, single non-blank line.
    # Measured length of ENTRY: 115 chars.
    assert isinstance(text, str) and text.strip(), "entry must be non-blank"
    assert text == text.strip(), "entry must have no leading/trailing whitespace"
    assert 1 <= len(text) <= 120, f"entry is {len(text)} chars, gate is 1-120"
    assert "\n" not in text, "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)

    # Readback check: what we wrote is exactly what we decided.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == text, "readback mismatch"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644


if __name__ == "__main__":
    main()

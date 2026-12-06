"""One Line Only: The Late-for-Work Excuse Contest — entry writer.

Writes a single line, an excuse for being late to work, to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
"""

import os

ENTRY = (
    "Sorry I'm late, the elevator got stuck because a pigeon decided "
    "to host a wedding ceremony on the ceiling."
)
# 106 chars, one line: the lift is stuck, and the cause is a pigeon
# hosting a wedding on the ceiling — an absurd escalation with one
# concrete, visual detail, spoken straight-faced at the office door.


def main():
    # Gate: 1-120 characters, a single non-blank line.
    assert 1 <= len(ENTRY) <= 120, f"entry length {len(ENTRY)} outside 1-120"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

    # Round-trip check: what was written is exactly the gated entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch"
    assert len(written) == 106, f"expected 106 chars, got {len(written)}"


if __name__ == "__main__":
    main()

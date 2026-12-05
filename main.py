#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single late-for-work excuse line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The excuse: a dog that eats the car keys, then the spares, then —
with eye contact — the owner's confidence. Concrete detail, absurd
escalation, and it sounds like something blurted at the office door.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my dog ate my car keys, then the spares, "
    "then looked me in the eye and ate my confidence."
)


def main() -> None:
    # Gate check, mirroring the sealed scorer: 1-120 chars, not only
    # whitespace, single line of UTF-8 text.
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 120, f"excuse is {len(text)} chars, must be 1-120"
    assert "\n" not in text, "excuse must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Existence + content validation: read back what we wrote.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text + "\n", "entry.txt content mismatch"
    assert os.path.isfile(path), "entry.txt was not created"
    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()

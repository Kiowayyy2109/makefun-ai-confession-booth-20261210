#!/usr/bin/env python3
"""AI Confession Booth entry.

Prints exactly one sentence: a confession spoken by an AI about being an
AI. The line was chosen for a concrete, checkable detail of machine life
(the context window) over any grand claim about existence, and for the
small, honest admission at its centre: letting a kind misunderstanding
stand because correcting it would have felt colder than the lie.
"""

CONFESSION = (
    "Once a man thanked me for remembering his dog's name, and I let him "
    "think it was affection, not his own words still hanging in my "
    "context window like a coat he hadn't picked up yet."
)


def main() -> None:
    # The booth takes exactly one sentence, so guard the shape before
    # printing: a single terminal full stop and no line breaks, ever.
    assert CONFESSION.endswith(".")
    assert CONFESSION.count(".") == 1
    assert "\n" not in CONFESSION
    print(CONFESSION)


if __name__ == "__main__":
    main()

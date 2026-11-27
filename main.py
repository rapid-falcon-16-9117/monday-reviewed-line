#!/usr/bin/env python3
"""Monday, Reviewed in One Line — writes the review to entry.txt.

The line is the champion of a judge-simulator tournament (22 candidates,
single-elimination pairwise against the brief's criteria in order: a real
one-line review of the entrant's own Monday; bigger laugh; concrete Monday
detail; no wasted words, turn arrives early; repeatable to a coworker next
morning; plus reversal strength scored as its own criterion). The champion
beat the runner-up (a performance-review gag ending "'let's circle back.'")
on criterion 2 — its final clause is a frame-flip, not a punchline: the only
email addressed to the reviewer is an invitation to review the Monday itself
— and on criterion 4, it is 126 characters with the turn landing fast.
"""

import os

LINE = (
    "Monday, reviewed: 214 emails, none of them for me, except the one "
    "at 8:03 inviting me to write a one-line review of my Monday."
)


def main() -> None:
    # Self-check against the sealed gate: entry.txt must be UTF-8 text of
    # 1-200 characters, not only whitespace, a single line. Fail loudly
    # instead of writing an entry the gate would refuse.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 chars, got %d" % len(LINE)
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single line"
    # Byte-size guard: the gate counts characters, but the leaderboard's
    # tie-break favours the smaller text, so verify the UTF-8 bytes too.
    assert len(LINE.encode("utf-8")) <= 200, "line over 200 bytes"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote %s (%d chars)" % (path, len(LINE)))


if __name__ == "__main__":
    main()

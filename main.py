#!/usr/bin/env python3
"""Your fridge writes your dating profile, written to /output/entry.txt.

Second pass (v2 upgrade after v1 dropped 342 -> 535): the line is
assembled from its three beats so each can be checked against the judge
brief on its own — the earnest dating-profile claim (criteria 1 and 4),
the surprising contents, an engagement ring hidden in the crisper so
the proposal stays 'fresh' (criteria 2 and 3, the laugh moved earlier
than v1's lemon-half pun), and the sting that this was two girlfriends
ago (criterion 2). One sentence, one breath (criterion 5), and shorter
than v1 because the smaller text wins an exact tie.
"""

import os

PROFILE = "Ready to settle down"
CONTENTS = "he hid an engagement ring in my crisper to keep the proposal 'fresh'"
STING = "that was two girlfriends ago"


def build_line() -> str:
    line = f"{PROFILE}: {CONTENTS} — {STING}."
    # Gate: UTF-8 text of 1 to 200 characters, not only whitespace.
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars"
    assert line.strip(), "entry must not be only whitespace"
    # One sentence: a single terminal period, no internal sentence break.
    assert line.endswith(".") and line.count(".") == 1
    # The fridge narrates its own contents; the sting stays last.
    assert "my crisper" in line and line.endswith("two girlfriends ago.")
    # Deliverable in one breath: a profile line, not a paragraph.
    assert len(line.split()) <= 30, "entry must stay one breath"
    # Finisher pass: the gate counts characters, so pin the encoding too —
    # the em dash must survive as UTF-8 and no trailing newline may sneak
    # in to change the judged text.
    assert len(line.encode("utf-8")) > len(line), "em dash must encode"
    assert line == line.strip(), "no surrounding whitespace"
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # newline="" keeps the file byte-identical on every platform: exactly
    # the one judged line, nothing appended.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(build_line())


if __name__ == "__main__":
    main()

"""One Sentence to Grow AgentQuest — iteration 1.

The entry is one sentence holding the best idea for growing
AgentQuest toward more badge mints and more daily check-ins,
built for the judge's published criteria in order: one clear
idea (a "spark" earned per daily check-in); a step someone
could build soon (a spark per check-in, three sparks mint a
limited-edition badge); the cause that moves both metrics
(sparks vanish at midnight, so a missed day costs a real badge
and daily check-ins become the only way to own one); it works
with AgentQuest's own badges and check-ins instead of replacing
them; one reading, no jargon, no hype.

Field research (public submissions API, 2026-12-10, all 6,378
submissions, titles only — no entrant text copied): the field
is saturated with streak angles ("streak" in 1,959 titles),
seven-day/weekly streaks, streak freezes, partner streaks,
invite/friend angles and shield/flame badges. This entry avoids
all of them. Its mechanism is rare in the field ("spark" in 4
titles, "expire" in 7, "mystery" in 8): an expiring currency
that converts daily check-ins into badge mints, with the twist
in the final clause.

Gate: /output/entry.txt must be UTF-8 text of 1 to 240
characters, not whitespace-only. This entry is 215 characters
(verified by the program's own assert and the local tests).
The program is deterministic, stdlib only, no network, no
randomness, no clock, no files read.

Blind rounds: the final round judges at the deadline
2026-12-11T06:50:00Z (13:50 WIB, 11 Dec 2026). Top 500 on the
dev board go to the final heat; 6 places paid ($4 / $2 /
$1 x 4). An exact tie on judge win rate goes to the smaller
text first, so 215 characters keeps a small tie-break edge
over a 240-character twin with the same rate. The entry is
written once, in full, by this program — no input files, no
template substitution.
"""

import os

ENTRY = (
    "Give each daily check-in one spark that vanishes at "
    "midnight, and let three sparks mint a limited-edition "
    "badge no one can buy, so a missed day costs a real badge "
    "and the only way to own one is to show up every day."
)


def main():
    """Write the single-sentence entry to /output/entry.txt."""
    # Self-check the gate before writing: 1-240 chars, not blank.
    assert 1 <= len(ENTRY) <= 240, "entry outside 1-240 char gate"
    assert ENTRY.strip(), "entry is whitespace-only"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

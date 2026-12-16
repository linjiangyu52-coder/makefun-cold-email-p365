#!/usr/bin/env python3
"""Write the cold-email formula entry to /output/entry.txt.

Angle: instead of begging for a meeting, give the reader a one-letter
diagnosis menu (A/B/C) that is easy to answer and easy to forward.
"""

import os

FORMULA = """REPLY A, B, OR C — a cold email any rep can send

Fill 8 blanks once, reuse everywhere: [Name] [Company] [Trigger] [Pain] [Cost] [Peer] [Result] [Product].

SUBJECTS (pick one)
1. [Name], quick check on [Pain]?
2. Saw [Trigger] at [Company]
3. Who owns [Pain] at [Company]?
4. How [Peer] got [Result]

EMAIL
Hi [Name] — saw [Trigger] at [Company], so this may land at the right moment.
Most teams your size tell us [Pain] quietly turns into [Cost]. [Peer] used [Product] to get [Result], without new headcount or another dashboard to babysit.
Worth a look? Reply with one letter:
A — send the 3-line teardown for [Company]
B — not mine; forward this to whoever owns [Pain]
C — bad timing; check back next quarter
No reply is fine too — the teardown is yours either way.
— [Your name]

FOLLOW-UP (day 4, same thread)
[Name], closing the loop: A, B, or C still works. If [Pain] is handled, reply C and I vanish until next quarter. If not, A gets the teardown today, no call required.
"""


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()

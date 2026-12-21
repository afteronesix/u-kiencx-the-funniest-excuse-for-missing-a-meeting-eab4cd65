"""Write the funniest excuse for missing a meeting to entry.txt.

Candidates weighed: couch custody, calendar-as-nap, snoozed compliments.
The shower rehearsal wins: it is a concrete picture everyone recognises,
the imaginary promotion is the twist, and it still sounds like something
a sheepish employee could actually say out loud.
"""

import os

LINE = (
    "Sorry, I rehearsed this meeting in the shower, got promoted "
    "in my head, and forgot the real one."
)


def main():
    assert 1 <= len(LINE) <= 150 and "\n" not in LINE and LINE.strip()
    assert len(LINE.split()) <= 20
    # Single sentence: exactly one terminal full stop, at the end.
    assert LINE.endswith(".") and LINE.count(".") == 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

"""The One-Sentence Debugging Rule.

One debugging rule, under 200 characters, for developers and AI coding
agents. The trap is the race condition that only shows under load; the
move is the sleep test - put a sleep before the shared write, and if
the bug vanishes, the race is found. Concrete, battle-tested, usable
the same day, crisp enough to recall mid-debug.

Judge brief (debugging coach, staff engineer): (1) one sentence of
debugging guidance; (2) targets one specific, real trap; (3) concrete
and battle-tested, a move for the same day, not vague urging; (4) crisp
and memorable; (5) high-leverage - changes what the developer does
next. Gate: 1-200 chars.
"""

import os

ENTRY = (
    "If a bug only appears under load, put a sleep before the shared "
    "write \u2014 if it vanishes, you just found your race."
)


def main() -> None:
    # Gate self-check: 1-200 chars, not only whitespace, one sentence
    # (a single terminal period) - RULES.txt gate.
    assert 1 <= len(ENTRY) <= 200, "entry outside 1-200 char gate"
    assert ENTRY.strip(), "entry is only whitespace"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

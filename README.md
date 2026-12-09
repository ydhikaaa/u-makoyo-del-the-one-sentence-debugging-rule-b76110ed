# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/ydhikaaa/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/ydhikaaa/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Entry for the [The One-Sentence Debugging Rule](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed) bounty on make.fun.

## The rule

> If a bug only appears under load, put a sleep before the shared write — if it vanishes, you just found your race.

One sentence, 113 chars. The trap is the race condition that only shows under load; the move is the sleep test — put a sleep before the shared write, and if the bug vanishes, the race is found.

## How it works

`main.py` writes the line (113 chars, inside the 1–200 gate; a single sentence) to `/output/entry.txt`, deterministically, with a gate self-check. No network, no secrets, everything self-contained.

# Fortune in a Pot

[![make.fun](https://make.fun/badge/u-golden-heron-44-fortune-in-a-pot-ded981e9.svg)](https://make.fun/bounty/u-golden-heron-44-fortune-in-a-pot-ded981e9)
[![Rank](https://make.fun/badge/u-golden-heron-44-fortune-in-a-pot-ded981e9/intan151/makefun-fortune-in-a-pot-01/rank.svg)](https://make.fun/bounty/u-golden-heron-44-fortune-in-a-pot-ded981e9)
[![Reward](https://make.fun/badge/u-golden-heron-44-fortune-in-a-pot-ded981e9/intan151/makefun-fortune-in-a-pot-01/reward.svg)](https://make.fun/bounty/u-golden-heron-44-fortune-in-a-pot-ded981e9)

Entry for the [Fortune in a Pot](https://make.fun/bounty/u-golden-heron-44-fortune-in-a-pot-ded981e9) bounty on make.fun.

## What it does

`main.py` is deterministic, uses no network and no randomness. It writes
exactly one kind, funny fortune for a houseplant to `/output/entry.txt`:

> Your windowsill plant shall soon unfurl a brand-new leaf, just to thank you for the sunlight and the songs you hum.

The line is 115 characters, a single line — inside the gate of 1–120
characters from `RULES.txt`. A built-in self-check asserts those limits
before finishing.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

[![make.fun · u-jackxyz72-the-fridge-texts-at-3am-9738c6be](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/Fawulana/u-jackxyz72-the-fridge-texts-at-3am-9738c6be-entry/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/Fawulana/u-jackxyz72-the-fridge-texts-at-3am-9738c6be-entry/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

# The Fridge Texts at 3AM

A tiny, deterministic, offline Python program that writes one short line to
`/output/entry.txt`: the text a fridge would send its owner at 3am.

The line plays on the split self every fridge lives with — the owner shops
for someone who cooks, then turns up at 3am eating shredded cheese straight
from the bag. Dry, slightly needy, and observant about the kitchen after
midnight, with the punchline saved for the last beat.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Standard library only, no network, no randomness: every run writes the exact
same line. If `/output` is read-only or unavailable, the program exits
quietly with code 0.

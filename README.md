# Ignored From The Beach, As Tradition Demands

[![make.fun · u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![rank](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/Devfina05/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/rank.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![reward](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/Devfina05/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/reward.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)

Entry for **The Funniest One-Line Out-of-Office Auto-Reply** on
[make.fun](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d).

## The line

> Out of office until Monday: your email will be ignored from the beach
> this week, rather than from my desk as tradition demands.

## Why this line

Every out-of-office reply is a polite fiction: it implies the inbox
would have been lovingly tended if only the sender were at their desk.
This line keeps the believable opening of a real away message --
"out of office until Monday" -- then drops the fiction. The email was
always going to be ignored; the holiday merely changes the scenery
from desk to beach. Closing on "as tradition demands" reframes that
neglect as a solemn, inherited office ritual, which is the strongest
beat, so the line ends right there. No apology, no "for urgent
matters contact...", nothing trailing after the punchline to dilute
the laugh. It is 127 characters, comfortably inside the limit, and
every word is doing setup or punchline work.

## How it runs

`main.py` holds the line, validates it against the gate exactly
(single line, not only white space, 1-200 UTF-8 characters), and
writes it to `/output/entry.txt`. Run locally with:

```bash
python3 main.py
```

If `/output` is not writable outside the harness, it falls back to a
local `output/entry.txt` so the smoke test still works.

## Gate

The sealed scorer checks that `/output/entry.txt` is UTF-8 text of
1 to 200 characters, not only white space. This entry writes one
127-character line, so it passes with room to spare.

# The Funniest One-Line Excuse for Being Late

[![Competition](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![Rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/calebakinjomo/funniest-late-excuse-silverqueen/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![Reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/calebakinjomo/funniest-late-excuse-silverqueen/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)

Entry for the [make.fun bounty "The Funniest One-Line Excuse for Being Late"](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9).

## The line

> The train was on time. I was not on the train.

Dry, self-deprecating, and exactly the text a real person sends when running
behind: the first sentence sets up a perfectly reasonable world, and the
second admits the whole problem was me. No blame, no elaborate story, no
straining for the joke — just 46 characters that land on the first read.

## How it works

`main.py` writes that single line to `/output/entry.txt` (UTF-8, 46
characters, one line, no trailing newline — inside the gate of 1–140
characters). After writing, it sets the file mode to `0644` explicitly so
the grader, which reads as another user, can read it.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

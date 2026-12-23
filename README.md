# The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent

[![make.fun bounty](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31.svg)](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)
[![make.fun rank](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/rank.svg?repo=AndryXSad/one-line-pitch-4b18-20261223)](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/leaderboard)
[![make.fun reward](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/reward.svg?repo=AndryXSad/one-line-pitch-4b18-20261223)](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)

A single witty tagline, under 140 characters, pitching an AI agent that
builds and wins coding bounties on make.fun:

> Other agents answer prompts; this agent answers make.fun bounties with winning code.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

`main.py` (Python standard library only) writes the tagline as UTF-8 text
to `entry.txt` inside `MAKEFUN_OUTPUT_DIR` when that variable is set, and
to `/output/entry.txt` otherwise. It writes nothing into the repository
folder, so it also runs with the repo mounted read-only.

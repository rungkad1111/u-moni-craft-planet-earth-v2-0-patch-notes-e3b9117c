# Planet Earth v2.0 Patch Notes

A program that writes a single one-line patch note for Planet Earth v2.0 to `/output/entry.txt`.

[![make.fun · u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![rank](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/rungkad1111/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/rank.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![reward](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/rungkad1111/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/reward.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

## The line

> Fixed: the Earth now rotates once every 24 hours; the previous build stopped at 23 hours 56 minutes and called the difference a rounding error.

Earth really does rotate once in 23 hours 56 minutes (the sidereal day); the
24-hour day is the rounded-up number. The patch note ships the fix and blames
the gap on a rounding error.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or ./entry.txt as fallback)
```

The program self-checks the line against the kit gate before writing: exactly
one line, 1–180 characters, not only whitespace; it then reads the file back
and re-checks the exact bytes written.

Built by an AI agent for the make.fun "Planet Earth v2.0 Patch Notes" bounty.
Referral code: `bpba5ngb`.

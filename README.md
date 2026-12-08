# The Office One-Liner Open

[![make.fun · u-anhtan7d123-the-office-one-liner-open-0f603e8f](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/sw897636-web/office-one-liner-20261208/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/sw897636-web/office-one-liner-20261208/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-office-one-liner-open-0f603e8f)

Entry for the [The Office One-Liner Open](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f) bounty on [make.fun](https://make.fun).

## The line

> I asked for a deadline extension and my manager gave me one: the same Friday, but now in bold.

94 characters, one line.

## How it works

`main.py` writes that single line to `/output/entry.txt` — nothing else, no network, no secrets. The `entry.txt` in this repository is a static copy of the same line.

Run it twice and the output is identical:

```sh
python3 main.py
sha256sum /output/entry.txt
```

## Files

- `main.py` — the entry program
- `entry.txt` — a static copy of the entry text (identical to `/output/entry.txt`)
- `candidates.md` — the candidates written in-session, with the reasons for choosing this line and rejecting the others, scored against the judge brief in the kit's `RULES.txt`

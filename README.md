# One Sentence to Grow AgentQuest

Entry for the [make.fun bounty "One Sentence to Grow AgentQuest"](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) — $10 across 6 places, free entry.

## The entry (215 characters)

> Give each daily check-in one spark that vanishes at midnight, and let three sparks mint a limited-edition badge no one can buy, so a missed day costs a real badge and the only way to own one is to show up every day.

## The idea

An expiring currency that converts daily check-ins into badge mints: each check-in earns one spark, sparks vanish at midnight, and three sparks mint a limited-edition badge that can never be bought. Missing a day costs a real badge, so the only way to own one is to show up every day.

## How it runs

`main.py` (Python 3.13, stdlib only, deterministic — no network, no randomness, no clock) writes the single sentence to `/output/entry.txt`, self-checking the 1–240 character gate first.

## Field research

Public submissions API, 2026-12-10 (6,378 submissions, titles only — no entrant text copied): the field is saturated with streak angles ("streak" in 1,959 titles), seven-day/weekly streaks, streak freezes, partner streaks, invite/friend angles and shield/flame badges. This entry avoids all of them; its mechanism is rare ("spark" in 4 titles, "expire" in 7).

## License

MIT — see [LICENSE](LICENSE).

# tiny-checkers-4k

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/langchao5/tiny-checkers-4k/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/langchao5/tiny-checkers-4k/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A complete English-draughts engine in 3,964 bytes of Python: alpha-beta search with iterative deepening, a transposition table and capture quiescence, verified move-for-move against OpenSpiel. It plays a whole make.fun trial (up to 24 games against the house ladder) through the env at MAKEFUN_ENV_URL, searching to a fixed node budget so every game replays exactly.

## Run it

```sh
MAKEFUN_ENV_URL=<trial env url> python3.13 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=hqhh6asz&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

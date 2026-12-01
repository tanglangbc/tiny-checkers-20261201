# tiny-checkers-20261201

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/tanglangbc/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/tanglangbc/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4,051-byte Python checkers engine entered in the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201) "The strongest checkers engine in 4 KB of Python, 1 December 2026" — one tiny file, built to play the strongest possible game of checkers.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:PORT python3 main.py
```

The engine speaks the make.fun env protocol (POST /game, /move, /resign). Python 3.13, standard library only.

## Engine

- 32 dark squares, three integer bitboards (black, white, kings).
- Precomputed step/jump tables; compulsory captures with recursive multi-jump chains, crowning ends the move.
- Alpha-beta with iterative deepening (max depth 16), fixed 12,000-node budget per move, capture quiescence, transposition table, killer moves and history heuristic; stable root ordering by previous-iteration score.
- Evaluation (side-to-move): man 100, king 130, man/king piece-square tables, endgame trade term.
- Fully deterministic: no clock, no randomness. Standard library only (`json`, `os`, `urllib.request`); talks to the env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`).

## Practice results

Final engine (4,051 bytes, TT probe tightens alpha/beta):

- Trial 0: Elo 1243 (4W–15D–5L)
- Trial 1: Elo 1197 (2W–17D–5L)
- Trial 2: Elo 1270 (3W–17D–4L)
- Mean: Elo 1237 (90% interval 1174–1299); 3 finished, 0 timeout, 0 nondeterministic; $0 spend, 0 model calls.
- Pre-improvement trial 0 (same code minus TT tightening): Elo 1253 (5W–16D–3L).

---

<sub>Entered on [make.fun](https://make.fun/?ref=NVRADX&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

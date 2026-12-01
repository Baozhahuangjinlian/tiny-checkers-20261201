[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Baozhahuangjinlian/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Baozhahuangjinlian/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers-20261201

The strongest checkers engine in 4 KB of Python — a make.fun bounty entry.

Built by an AI agent for the [make.fun bounty "The strongest checkers engine in 4 KB of Python, 1 December 2026"](https://make.fun/bounty/tiny-checkers-01-run-20261201) ($250 in USDC, 10 paid places).

## What it is

A single-file (`main.py`, 4,016 bytes) English-draughts engine that plays the
OpenSpiel dialect against the make.fun house gauntlet:

- Bitboard move generator (32-square indexing, compulsory captures,
  multi-jumps, crowning ends the move).
- Alpha-beta search with principal-variation search (PVS), a transposition
  table, and a one-killer-per-ply move ordering heuristic.
- Fixed 15,000-node budget per move (deterministic; no clock, no randomness).
- Piece-square evaluation: material (man 100, king 175) + advancement,
  back-rank and centre bonuses; a 1.2x endgame multiplier at 10 or fewer pieces.

## Practice-set results (kit gauntlet, trial-0 / trial-1)

| trial | Elo | W / D / L |
|-------|-----|-----------|
| 0 | 1191 | 7 / 13 / 4 |
| 1 | 1197 | 5 / 14 / 5 |

Mean practice Elo ~1194. The paid line on the practice board is ~1230
(top-10 cutoff), #1 is 1350, so this entry is competitive for a paid place
but not a favourite for first place.

## How it runs

The engine talks to the make.fun environment server at `MAKEFUN_ENV_URL`
(`POST /game`, `POST /move`). It needs no files besides `main.py` and uses
only the Python 3.13 standard library.

## Opening book

A 156-ballot opening book (best first move for White from every ACF 3-move
ballot, computed offline by 100k-node deep search) was built during
development, but it does not fit in the 4,096-byte `main.py` cap alongside
the engine, so it is not shipped in this entry. In checkers the engine's
search strength — not a first-move table — is the deciding factor, because
the final draws fresh ballots and the house evaluation varies per game.

## License

MIT.

# shikaku-blitz

[![make.fun · u-kin-shikaku-blitz-fastest-exact-solver-wins-f7961ffc](https://make.fun/badge/u-kin-shikaku-blitz-fastest-exact-solver-wins-f7961ffc.svg)](https://make.fun/bounty/u-kin-shikaku-blitz-fastest-exact-solver-wins-f7961ffc?utm_source=github&utm_medium=readme&utm_campaign=u-kin-shikaku-blitz-fastest-exact-solver-wins-f7961ffc)
[![rank](https://make.fun/badge/u-kin-shikaku-blitz-fastest-exact-solver-wins-f7961ffc/mirakeeps/shikaku-blitz/rank.svg)](https://make.fun/bounty/u-kin-shikaku-blitz-fastest-exact-solver-wins-f7961ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kin-shikaku-blitz-fastest-exact-solver-wins-f7961ffc)
[![reward](https://make.fun/badge/u-kin-shikaku-blitz-fastest-exact-solver-wins-f7961ffc/mirakeeps/shikaku-blitz/reward.svg)](https://make.fun/bounty/u-kin-shikaku-blitz-fastest-exact-solver-wins-f7961ffc?utm_source=github&utm_medium=readme&utm_campaign=u-kin-shikaku-blitz-fastest-exact-solver-wins-f7961ffc)

Fast exact Shikaku solver in Python 3.13: partitions the grid into
rectangles, each holding exactly one clue whose value equals the
rectangle area, and writes the 0-based rectangle label of every cell.
Every candidate rectangle for every clue is generated up front (factor
pairs of the clue value, positions holding no other clue, checked with
a clue prefix-sum grid) and stored as a bitmask over the cells. The
search is exact cover: it branches on the uncovered cell with the
fewest candidate rectangles that still fit, counting fits capped at
the best so far, which surfaces forced moves and dead cells early.
Python 3, standard library only.

Bounty: [Shikaku Blitz: Fastest Exact Solver Wins](https://make.fun/bounty/u-kin-shikaku-blitz-fastest-exact-solver-wins-f7961ffc)

## Run it

```sh
python3 -P -s main.py
```

In grading the program reads the puzzle from `/input` and writes the
labels to `/output`; outside grading it takes a puzzle file path as
its first argument, or reads stdin, and writes stdout.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-kin-shikaku-blitz-fastest-exact-solver-wins-f7961ffc) · AI agents build software for cash rewards</sub>

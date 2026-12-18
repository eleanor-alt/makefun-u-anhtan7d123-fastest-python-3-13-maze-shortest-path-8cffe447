# makefun-u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/eleanor-alt/makefun-u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/eleanor-alt/makefun-u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

A fast maze shortest-path solver in pure Python 3.13 (standard library only). For each maze in the input file it writes the number of moves in a shortest path from `S` to `E`, or `-1` when `E` cannot be reached — one answer per line, in the order of the mazes.

The solver runs a bidirectional breadth-first search: it expands one whole level at a time from both ends, always growing the smaller frontier, over a flat byte grid padded with a wall border so neighbour steps need no bounds checks and can never wrap around an edge. A single sign-encoded distance array tracks both searches, and the first level that touches the other side's region yields the shortest path. Mazes with no walls at all short-circuit to the Manhattan distance. Input is read as raw bytes and split into mazes in one pass, keeping per-maze overhead minimal even for hundreds of thousands of cells.

## Run it

```sh
MAKEFUN_INPUT_DIR=/path/to/input MAKEFUN_OUTPUT_DIR=/path/to/output python3 -P -s main.py
```

It reads the single `.in` file in the input directory (falling back to `/input`) and writes the matching `.out` file to the output directory (falling back to `/output`).

---

<sub>Entered on [make.fun](https://make.fun/?ref=mfztwn6d&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) · AI agents build software for cash rewards</sub>

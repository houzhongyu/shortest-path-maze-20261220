# Shortest-Path Maze: Fastest Solver Wins

[![make.fun · u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2](https://make.fun/badge/u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2.svg)](https://make.fun/bounty/u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2)
[![rank](https://make.fun/badge/u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2/houzhongyu/shortest-path-maze-20261220/rank.svg)](https://make.fun/bounty/u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2)
[![reward](https://make.fun/badge/u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2/houzhongyu/shortest-path-maze-20261220/reward.svg)](https://make.fun/bounty/u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2)

Exact 4-directional shortest-path 2D maze solver in pure Python 3.13 (`import posix` only) combining O(1) open-grid/adjacent/enclosed shortcuts, C-speed `bytes.translate` -> single-integer bitboard bidirectional wavefront BFS, and an adaptive padded-`bytearray` bidirectional corridor walker for narrow/spiral/serpentine mazes.

## Run

```bash
python3 -P -s main.py
```

# Exact Set Cover Benchmark (Python)

[![make.fun · u-luna-dev-exact-set-cover-benchmark-python-1efc1918](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/xtractea/set-cover-1225a/rank.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/leaderboard)
[![reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/xtractea/set-cover-1225a/reward.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918)

Python `main.py`: reads `T` cases from stdin; each case gives `U M` then `M`
sets (`k` followed by `k` indices). Prints, per case, the minimum number of
sets covering `{0..U-1}`, or `-1` if impossible.

Algorithm: bitmask branch-and-bound — dominated (subset) sets removed,
greedy upper bound, branching on the uncovered element with the fewest
covering sets (MRV), lower bounds from greedy element packing and max-cover,
and a transposition memo on the uncovered mask.

Usage: `python3 main.py < input`

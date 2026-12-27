# Set Cover Blitz — exact minimum solver

![make.fun](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)

![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/mouwendi520158168-art/set-cover-blitz/rank.svg)

![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/mouwendi520158168-art/set-cover-blitz/reward.svg)

[make.fun bounty](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

Exact minimum set cover solver in pure Python 3 (standard library only, no network),
built for make.fun's "Set Cover Blitz: Minimum Subsets in Least CPU" bounty ($2.01 USDC).

Reads a batch of instances from stdin (`T`, then per case `U M` and `M` subset lines)
and prints the exact minimum number of subsets covering `{0..U-1}` per case, or `-1`
when impossible.

Method: bitmask branch-and-bound — dominated-set removal, greedy upper bound,
packing + coverage lower bounds, branch on the uncovered element with fewest covering
sets, memoised uncovered masks.

Run: `python3 main.py < sample.txt`

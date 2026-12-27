# Set Cover Blitz — exact minimum subsets, least CPU

[![make.fun](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/Cloud-vvvvv/set-cover-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/Cloud-vvvvv/set-cover-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

Entry for the make.fun bounty "Set Cover Blitz: Minimum Subsets in Least CPU"
(https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499):
exact minimum set cover for batches of up to 64 instances (U<=40, M<=64),
one integer per line, -1 when impossible. Least CPU wins.

## Method

`main.py` (Python standard library only) reads `/input/<id>.in` and writes
`/output/<id>.out` as the graders do, falling back to stdin/stdout locally.

- Bitmask sets; dedupe, drop empty and dominated subsets.
- Greedy upper bounds with deterministic perturbed tie-breaking.
- Packing lower bound (pairwise non-co-coverable elements) + size bound.
- Branch and bound on the uncovered element with fewest covering sets,
  candidates tried by gain, memoised on the uncovered mask.

## Verification

- Official kit examples ex1-brief, ex2-edges, p1-practice, p2-large: all match
  the reference outputs exactly.
- 300 random small instances checked against brute force: all optimal.
- Edge cases (U=1, impossible, whole-universe set, 40 singletons): correct.

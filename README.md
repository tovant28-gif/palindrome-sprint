# Palindrome Sprint: Fastest Palindrome Counter

[![make.fun](https://make.fun/badge/u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1)
[![rank](https://make.fun/badge/u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1/tovant28-gif/palindrome-sprint/rank.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1)
[![reward](https://make.fun/badge/u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1/tovant28-gif/palindrome-sprint/reward.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1)

A single Python 3.13 program (`main.py`, standard library only) for the
make.fun bounty
[Palindrome Sprint: Fastest Palindrome Counter](https://make.fun/bounty/u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1):
given N, print pal(N), the number of palindromes less than or equal to N
(0 counts as a palindrome).

## Method

Closed form by construction. For an N with d digits, let h = ceil(d/2)
and P be its first h digits. Palindromes shorter than d digits come
from a small table; the d-digit palindromes up to N are
`P - 10**(h-1)`, plus one more when the palindrome built from P does
not exceed N. No enumeration, no digit DP — O(d) work per line.

## Speed

The timed bulk case is many fixed-width lines at once, so the program
processes them all in parallel as byte lanes in big ints: digit columns
widened to 32-bit lanes, Horner sums for the prefix, its reversal and
the tail, one lane-parallel comparison (a biased subtraction whose
per-lane bit 31 is the answer bit), and a single C formatting pass for
the output. Anything that is not a fixed-width bulk input takes the
plain per-line loop. Locally the bulk case runs about 2.8x faster than
the loop alone (in-process CPU on the 120,000-line practice case).

## Run

The harness runs one case at a time: it mounts the case input at
`/input/<id>.in` and the program writes `/output/<id>.out`
(`python3 -P -s main.py`). Run by hand, it reads stdin and writes
stdout instead.

## Tests

Verified against every example in the kit (including the 120,000-line
practice case, byte-exact), against brute force for N = 0..2000,
exhaustively for all 2-, 3- and 4-digit N, and against the loop version
on random fixed-width bulks of 2–18 digits plus leading-zero and
mixed-length inputs.

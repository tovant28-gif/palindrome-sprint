"""Palindrome Sprint: count palindromes <= N, fast.

Reads the case file /input/<id>.in (one integer N per line) and writes
/output/<id>.out (one count per line).  A palindrome is a non-negative
integer whose decimal digits read the same forwards and backwards;
0 counts.

Method (own work, standard library only): closed form by construction.
For an N with d digits, let h = ceil(d/2) and P be the first h digits.
Every palindrome shorter than d digits is counted from a table, then
the d-digit palindromes <= N are P - 10**(h-1), plus one more when the
palindrome built from P does not exceed N.

Speed: when the whole input is many fixed-width lines (the timed bulk
case), all lines are processed at once as byte lanes in big ints --
digit columns widened to 32-bit lanes, Horner sums for the prefix, its
reversal and the tail, one lane-parallel comparison, and a single C
formatting pass for the output.  Anything else takes the plain loop.
"""

import os
import struct
import sys

# ASCII digit -> value, for bytes.translate (other bytes unchanged).
_TAB = bytes([i - 48 if 48 <= i <= 57 else i for i in range(256)])

# CUM[d] = palindromes with fewer than d digits, including 0.
_C = [0, 1]
for _d in range(1, 40):
    _C.append(_C[-1] + 9 * 10 ** ((_d - 1) // 2))
CUM = tuple(_C)
POW = tuple(10 ** i for i in range(20))


def solve_loop(data):
    out = []
    ap = out.append
    for b in data.split():
        d = len(b)
        h = (d + 1) // 2
        p = b[:h]
        t = CUM[d] + int(p) - POW[h - 1]
        if p[::-1][d & 1:] <= b[h:]:
            t += 1
        ap(str(t))
    return ("\n".join(out) + "\n").encode() if out else b""


def solve_fast(data, n, d):
    """All n lines are d digits (first digit != '0'), d <= 18."""
    h = (d + 1) // 2
    w = d + 1
    dt = data.translate(_TAB)
    cols = []
    for j in range(d):
        ba = bytearray(4 * n)
        ba[0::4] = dt[j::w]
        cols.append(int.from_bytes(ba, "little"))
    p = cols[0]
    for c in cols[1:h]:
        p = p * 10 + c
    m = h - (d & 1)  # digits of the mirrored half
    if m:
        r = cols[m - 1]
        for k in range(m - 2, -1, -1):
            r = r * 10 + cols[k]
    else:
        r = 0
    if h < d:
        t = cols[h]
        for c in cols[h + 1:]:
            t = t * 10 + c
    else:
        t = 0
    lanes = int.from_bytes(b"\x01\x00\x00\x00" * n, "little")
    # Per lane: t + 2**31 - r stays inside its 32-bit lane, so bit 31 of
    # each lane is 1 exactly when the built palindrome is <= N.
    x = t + 0x80000000 * lanes - r
    ans = p + (CUM[d] - POW[h - 1]) * lanes + ((x >> 31) & lanes)
    return (b"%d\n" * n) % struct.unpack(
        "<%dI" % n, ans.to_bytes(4 * n, "little"))


def solve(data):
    nl = data.find(b"\n")
    if nl > 0:
        n = data.count(b"\n")
        if (n >= 100 and nl <= 18 and len(data) == n * (nl + 1)
                and b"0" not in data[0::nl + 1]):
            return solve_fast(data, n, nl)
    return solve_loop(data)


def main():
    try:
        names = [x for x in os.listdir("/input") if x.endswith(".in")]
        name = names[0]
    except (OSError, IndexError):
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
        return
    with open("/input/" + name, "rb") as f:
        data = f.read()
    with open("/output/" + name[:-3] + ".out", "wb") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()

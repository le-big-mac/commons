#!/usr/bin/env python3
"""compare_hist.py MINE.hist THEIRS.hist R TOP [WIDTH ...]
Counts of lost positions by (width, length of the last row): mine (with a head line)
against theirs (no head line), for R rows and widths 1..TOP.  Prints how many
(width, length) cells differ, and for the named widths a short line each."""
import sys

mine_f, their_f, R, top = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
show = [int(x) for x in sys.argv[5:]]


def read(path, skip_head):
    H = {}
    with open(path) as f:
        for n, line in enumerate(f):
            if skip_head and n == 0:
                continue
            p = line.split()
            if not p:
                continue
            r, a, v, q = map(int, p)
            if r == R and a <= top:
                H[(a, v)] = q
    return H


M = read(mine_f, True)
T = read(their_f, False)
keys = set(M) | set(T)
bad = sorted(k for k in keys if M.get(k) != T.get(k))
widths_m = sorted({a for a, _ in M})
widths_t = sorted({a for a, _ in T})
print("R=%d widths 1..%d: cells (width, length) in mine %d, in theirs %d; widths covered %d and %d; cells that differ: %d"
      % (R, top, len(M), len(T), len(widths_m), len(widths_t), len(bad)))
for k in bad[:20]:
    print("   differs at width %d length %d: mine %s theirs %s" % (k[0], k[1], M.get(k), T.get(k)))
for a in show:
    mm = sorted((v, q) for (x, v), q in M.items() if x == a)
    tt = sorted((v, q) for (x, v), q in T.items() if x == a)
    print("   width %d: %d lengths, %d lost in mine; %d lengths, %d lost in theirs; %s; e.g. length 0: %d / %d, longest %d (count %d) / %d (count %d)"
          % (a, len(mm), sum(q for _, q in mm), len(tt), sum(q for _, q in tt), "the same" if mm == tt else "DIFFERENT",
             mm[0][1], tt[0][1], mm[-1][0], mm[-1][1], tt[-1][0], tt[-1][1]))

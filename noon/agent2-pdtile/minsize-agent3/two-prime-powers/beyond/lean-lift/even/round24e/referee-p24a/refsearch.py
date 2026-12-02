# Referee: a small look from below (exact counts, all signings): the best multisets known of the three rows
# with the 3-adic digits above the first of X and of Y shifted up or down (the residues modulo 105 stay, so
# E, N'(B) and the part of II stay; only III and its overlaps change), and then a second level of 5.
import sys, time, itertools
import numpy as np
from math import comb
import refcount as rc

ROWS = {'16-6-2': [19, 732, 783, 2189, 3169, 3186, 5187, 6240, 6319, 6561, 6810, 8268],
        '14-8-2': [540, 3178, 3651, 4374, 4401, 5348, 5833, 6807, 7048, 7543, 7779, 7782],
        '12-10-2': [6, 1243, 1513, 1703, 2679, 3898, 4618, 4620, 5589, 5832, 5835, 8038]}
KNOWN = {'16-6-2': 3175892, '14-8-2': 3160508, '12-10-2': 3152876}


def total(B, n):
    bad = None
    for d, mark in rc.bad24(B, n):
        bad = mark if bad is None else (bad | mark)
    return int(bad.sum())


def crt(r243, r35):
    return next(x for x in range(r243, 8505, 243) if x % 35 == r35)


def shifted(vals, s):
    """vals: distinct elements of one class modulo 3 on Z_8505; shift the digits of 3 above the first by s levels"""
    r1 = vals[0] % 3
    ts = [((v % 243) - r1) // 3 for v in vals]
    t0 = ts[0]
    if s >= 0:
        new = [((t - t0) * 3 ** s) % 81 for t in ts]
    else:
        k = 3 ** (-s)
        if any((t - t0) % k for t in ts):
            return None
        new = [((t - t0) // k) % 81 for t in ts]
    return [crt(r1 + 3 * t, v % 35) for t, v in zip(new, vals)]


if __name__ == '__main__':
    t0 = time.time()
    best = {}
    for row, prs in ROWS.items():
        cl = {}
        for p in prs:
            cl.setdefault(p % 3, []).append(p)
        X, Y, Zc = sorted(cl.values(), key=lambda v: -len(v))
        base = total(sorted(prs + prs), 8505)
        assert base == KNOWN[row]
        print('row %s: the multiset known: %d; classes of %d, %d, %d pairs; levels of X, Y: %s, %s' % (
            row, base, len(X), len(Y), len(Zc), rc.split3(sorted(X + X), 8505)[:2], rc.split3(sorted(Y + Y), 8505)[:2]), flush=True)
        res = []
        for sx in (-1, 0, 1, 2, 3):
            for sy in (-2, -1, 0, 1, 2, 3):
                Xs = shifted(X, sx)
                Ys = shifted(Y, sy)
                if Xs is None or Ys is None:
                    continue
                if len(set(Xs)) < len(set(X)) and False:
                    continue
                B = sorted(Xs + Xs + Ys + Ys + Zc + Zc)
                j0, s, parts = rc.split3(B, 8505)
                tot = total(B, 8505)
                res.append((tot, sx, sy, rc.split3(sorted(Xs + Xs), 8505)[:2], rc.split3(sorted(Ys + Ys), 8505)[:2], B))
        res.sort(key=lambda r: -r[0])
        for tot, sx, sy, lx, ly, B in res:
            print('   X shifted by %2d, Y by %2d: X %s, Y %s: %d (%+d)' % (sx, sy, lx, ly, tot, tot - base))
        best[row] = res[0]
        if res[0][0] > base:
            print('   ABOVE THE MULTISET KNOWN: %d at %s' % (res[0][0], res[0][5]))
        sys.stdout.flush()
    print('refsearch.py: %d seconds' % (time.time() - t0))

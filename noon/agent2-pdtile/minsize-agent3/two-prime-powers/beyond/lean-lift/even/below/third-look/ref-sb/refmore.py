"""Further numbers of the changed sentences: the crosses of 10 to 24 elements, the comb of 44 elements, the arithmetic of
the estimate in Remark (g), stale phrases in the final text, and the printed blocks against the author's output files."""
import re
import sys
from fractions import Fraction as F
from math import comb, prod

sys.path.insert(0, ".")
import reftau as R     # prints its own table again (kept in the output)

print()
print("=" * 30, "refmore")


def Pn(n, u):
    if n == 0:
        return F(1) if u == 0 else F(0)
    if (n + u) % 2 or abs(u) > n:
        return F(0)
    return F(comb(n, (n + u) // 2), 2 ** n)


def partitions(total, n, hi=None):
    """nonincreasing lists of n numbers >= 1 with the given sum"""
    if hi is None:
        hi = total
    if n == 0:
        if total == 0:
            yield ()
        return
    for a in range(min(hi, total - (n - 1)), 0, -1):
        if a * n < total:
            break
        for rest in partitions(total - a, n - 1, a):
            yield (a,) + rest


def cross_share(corner, row, col):
    """share of the signings bad at 35, not at 5, not at 7: row sums alpha != 0, column sums beta != 0, corner alpha + beta"""
    tot = F(0)
    for al in range(-min(row), min(row) + 1):
        if al == 0:
            continue
        pr = prod(Pn(n, al) for n in row)
        if pr == 0:
            continue
        for be in range(-min(col), min(col) + 1):
            if be == 0:
                continue
            pc = prod(Pn(n, be) for n in col)
            if pc == 0:
                continue
            tot += pr * pc * Pn(corner, al + be)
    return tot


print("1. all crosses of m elements on Z_35 (a row of four places, a column of six, a corner that may be empty; every other place occupied)")
counts = []
for m in range(10, 26, 2):
    best, args, n = F(0), [], 0
    for corner in range(0, m - 9):
        rest = m - corner
        for r in range(4, rest - 5):
            for row in partitions(r, 4):
                for col in partitions(rest - r, 6):
                    n += 1
                    v = cross_share(corner, row, col)
                    if v > best:
                        best, args = v, [(corner, row, col)]
                    elif v == best:
                        args.append((corner, row, col))
    counts.append(n)
    print("   m = %d: %d crosses; largest share = c_(m-9)/256: %s; attained at %s" % (m, n, best == R.c(m - 9) / 256, args))
print("   counts:", counts)

print()
print("2. the comb of 44 elements: a row of singles with a corner of 26, a row of pairs with a corner of 1, a column of five singles")


def comb_share(rows, col):
    """rows: list of (corner, four sizes); col: the sizes of the column off the corners"""
    tot = F(0)
    for be in range(-min(col), min(col) + 1):
        if be == 0:
            continue
        pc = prod(Pn(n, be) for n in col)
        if pc == 0:
            continue
        full, zero = F(1), F(1)
        for corner, sizes in rows:
            Rb = sum(Pn(corner, al + be) * prod(Pn(n, al) for n in sizes) for al in range(-min(sizes), min(sizes) + 1))
            R0 = Pn(corner, be) * prod(Pn(n, 0) for n in sizes)
            full *= Rb
            zero *= R0
        tot += pc * (full - zero)
    return tot


sh = comb_share([(26, (1, 1, 1, 1)), (1, (2, 2, 2, 2))], (1, 1, 1, 1, 1))
m, N = 44, 15
E = max(-((-N * 24) // 35), 9)
A = -((-24 * m) // 35)
b3d = F(1, 2 ** (E - 1)) * R.c(max(1, A - 2 * (E - 1)))
print("   share = %.6e ; Lemma 3 (d) with N = 15, E = %d, A = %d: %.6e ; quotient %.4f ; 1/quotient %.3f" % (float(sh), E, A, float(b3d), float(sh / b3d), float(b3d / sh)))
# the same comb by a count over signings is not made here (2^44); the formula on a small comb against a count:
import itertools


def brute(elems):
    """elems: list of residues modulo 35; count signings bad at 35, not at 5, not at 7 (exact, by class sums)"""
    cnt = 0
    for signs in itertools.product((1, -1), repeat=len(elems)):
        s = [0] * 35
        for e, sg in zip(elems, signs):
            s[e] += sg
        # bad at 35 iff s lies in the span of the cosets of order 5 and of order 7: s[x] = lam[x mod 7] + mu[x mod 5]
        ok = True
        base = s[0]
        for x in range(35):
            a, b = x % 5, x % 7
            xa = next(y for y in range(35) if y % 5 == a and y % 7 == 0)
            xb = next(y for y in range(35) if y % 5 == 0 and y % 7 == b)
            if s[x] != s[xa] + s[xb] - base:
                ok = False
                break
        if not ok:
            continue
        s5 = [sum(s[x] for x in range(35) if x % 5 == a) for a in range(5)]
        s7 = [sum(s[x] for x in range(35) if x % 7 == b) for b in range(7)]
        if len(set(s5)) == 1 or len(set(s7)) == 1:
            continue
        cnt += 1
    return cnt


def crt(a, b):
    return next(x for x in range(35) if x % 5 == a and x % 7 == b)


# a small comb with two rows: column a = 0 (b = 0..6), rows b = 0 and b = 1 (a = 1..4), corners (0,0) and (0,1)
rows = [(2, (1, 1, 1, 1)), (1, (1, 1, 1, 1))]
col = (1, 1, 1, 1, 1)
elems = []
for bi, (corner, sizes) in enumerate(rows):
    elems += [crt(0, bi)] * corner
    for a, n in zip(range(1, 5), sizes):
        elems += [crt(a, bi)] * n
for b, n in zip(range(2, 7), col):
    elems += [crt(0, b)] * n
print("   a comb of %d elements with two rows: count over all signings %d ; formula %s"
      % (len(elems), brute(elems), comb_share(rows, col) * 2 ** len(elems)))
elems = [crt(a, 0) for a in range(1, 5)] + [crt(0, b) for b in range(2, 7)] + [crt(0, 1)] * 3
print("   the cross of Remark (f) at m = 12: count over all signings %d ; c_3/256 * 2^12 = %s" % (brute(elems), R.c(3) / 256 * 2 ** 12))

print()
print("3. the arithmetic of the estimate in Remark (g), with W'_alpha(1) = 4097/16777216 (P2's Lemma J')")
W1 = F(4097, 16777216)
for m in (26, 28, 30, 32, 34, 40):
    t57 = R.T(m, ((5, 1), (7, 1)))[0]
    t5 = R.term5_star(m)[0]
    new = max(t57, t5 + min(t57, W1 / 2))
    ts = R.tau_star(m)
    print("   m = %d: tau* = %.7f ; T(m;{5,7}) = %.7f, term of 5 = %.7f ; replaced: %.7f ; in the place of tau*: %.7f ; below 0.0034766: %s"
          % (m, float(ts), float(t57), float(t5), float(new), float(ts - t57 - t5 + new), ts - t57 - t5 + new < F(34766, 10 ** 7)))

print()
print("4. phrases in the final text (line breaks taken out)")
final = " ".join(open("../../sb/result.final.md", encoding="utf-8").read().split())
old = " ".join(open("../../sb/result.as-at-second-look.md", encoding="utf-8").read().split())
for ph in ["read by nobody but its referee and me", "read by nobody", "below 0.17", "up to six", "best cross", "one direction unchecked",
           "2000 ≤ 2418", "exact counts", "there is no such check", "I did not run", "on the same day", "about ten times",
           "the other direction I did not check", "at the revision", "at the first revision", "I did not compute", "0.61052", "4.604",
           "0.000118", "three cells or more", "0.030340", "Theorem V", "by its report", "by their reports", "by their second reports"]:
    print("   %-45r final %2d, as at the second looks %2d" % (ph, final.count(ph), old.count(ph)))

print()
print("5. the printed blocks of the final text against the author's output files (every line of a block in the file?)")
text = open("../../sb/result.final.md", encoding="utf-8").read()
blocks = re.findall(r"```\n(.*?)```", text, flags=re.S)
import os
outs = {}
for fn in sorted(os.listdir("../../sb")):
    if fn.endswith(".out"):
        outs[fn] = set(l.rstrip() for l in open(os.path.join("../../sb", fn), encoding="utf-8").read().split("\n"))
for i, b in enumerate(blocks):
    lines = [l.rstrip() for l in b.split("\n") if l.strip()]
    hits = sorted(((sum(1 for l in lines if l in s), fn) for fn, s in outs.items()), reverse=True)[:1]
    n, fn = hits[0]
    missing = [l for l in lines if l not in outs[fn]]
    print("   block %2d: %3d lines; best file %-28s has %3d of them%s" % (i + 1, len(lines), fn, n, "" if not missing else " ; NOT in it: " + repr(missing[:3])))

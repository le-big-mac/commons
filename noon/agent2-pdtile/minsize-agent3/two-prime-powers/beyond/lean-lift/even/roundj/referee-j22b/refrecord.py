# Referee j22b, item 3: the box's multiset, cut from the common brief of this round, counted by refcount.py
# (all 2^22 signings, every divisor of 93555); then the author's counter (a copy of roundj/j22/cnt22.py, read-only,
# copied into this folder as authcnt.py and not changed) held against mine, divisor by divisor and signing by signing,
# on further multisets.
import re, sys, random, time
import numpy as np
import refcount as rc
import authcnt as ac

EVEN = "/home/agent3/lean/lift-check/even/"
t0 = time.time()


def flat(path):
    return re.sub(r"\s+", " ", open(path, encoding="utf-8").read())


jb = flat(EVEN + "roundj/brief-j-COMMON.md")
k = jb.index("> **Twenty-two elements (roles T22")
box = jb[k:jb.index("Given the earlier texts that the seven name.", k)]
mm = re.search(r"the eleven pairs at \[([0-9, ]+)\] on Z_(\d+) = Z_\(3\^5·5·7·11\)", box)
vals = [int(x) for x in mm.group(1).split(",")]
n = int(mm.group(2))
assert len(vals) == 11 and n == 93555 == 3 ** 5 * 5 * 7 * 11
B = sorted(vals + vals)
print("cut from the box in the common brief: the eleven values", vals, "on Z_%d" % n)
print("divisors of %d: %d" % (n, len(rc.all_divisors(n))))
fs = rc.first_split(B, n)
print("first split (my function): %s at level %s of 3" % fs)
r = rc.count(B, n, keep=True)
print("MINE: bad signings %d of %d; with sum 0: %d (of them bad: %d); outside sum 0: %d; divisors gone through: %d"
      % (r["bad"], 1 << len(B), r["sum0"], r["sum0_bad"], r["outside"], r["ndiv"]))
print("   bad at each divisor (divisors with a bad signing):", {d: c for d, c in r["per"].items() if c})
assert r["bad"] == 836930, r["bad"]
assert r["sum0"] == 705432 and r["sum0_bad"] == 705432
assert r["outside"] == 131498
assert fs[0] == (18, 2, 2)
assert 705432 + 131498 == 836930 and (1 << 22) == 4194304
from fractions import Fraction
assert Fraction(836930, 4194304) == Fraction(418465, 2097152)
print("ASSERTED: 836930 bad, 705432 with sum 0 (all bad), 131498 outside, first split (18,2,2); 836930/4194304 = 418465/2097152")
# bad at a divisor prime to 3, outside sum 0 (the text's 8206); bad at 3 (the text's 281996)
s = rc.sign_sums(22)
zero = s == 0
p3 = np.zeros(1 << 22, dtype=bool)
for d, a in r["arrs"].items():
    if d % 3:
        p3 |= np.unpackbits(a)[:1 << 22].astype(bool)
print("   outside sum 0 and bad at a divisor prime to 3: %d (the text: 8206); bad at d = 3: %d (the text: 281996)"
      % (int((p3 & ~zero).sum()), r["per"][3]))
from math import comb
print("   4*C(18,9) + 87516 =", 4 * comb(18, 9) + 87516, "; C(22,11) =", comb(22, 11))
print("time so far: %.1f s" % (time.time() - t0))
sys.stdout.flush()


def hold(name, B, n):
    """the author's counter against mine: per divisor the whole boolean arrays, and the totals"""
    B = list(B)
    mine = rc.count(B, n, keep=True)
    ndiff = 0
    tot = np.zeros(1 << len(B), dtype=bool)
    for d in rc.all_divisors(n):
        theirs = ac.bad_at(B, d)
        tot |= theirs
        m_arr = np.unpackbits(mine["arrs"][d])[:1 << len(B)].astype(bool)
        if not (m_arr == theirs).all():
            ndiff += 1
            print("   DIFFERENCE at d =", d)
    theirs_res = ac.count(B, n)
    same_tot = bool((tot == mine["tot"]).all())
    print("%s: n = %d, %d elements, %d different values, first split mine %s / the author's %s"
          % (name, n, len(B), len(set(B)), rc.first_split(B, n), ac.first_split(B, n)))
    print("   mine: bad %d, sum 0 %d, outside %d; the author's: bad %d, sum 0 %d, outside %d; divisors %d; "
          "divisors at which the two sets of bad signings differ: %d; the unions equal signing by signing: %s"
          % (mine["bad"], mine["sum0"], mine["outside"], theirs_res["bad"], theirs_res["sum0"], theirs_res["outside"],
             mine["ndiv"], ndiff, same_tot))
    assert ndiff == 0 and same_tot and mine["bad"] == theirs_res["bad"] and mine["outside"] == theirs_res["outside"]
    assert rc.first_split(B, n) == ac.first_split(B, n)
    sys.stdout.flush()
    return mine


# (a) the box's multiset itself, the author's counter
ar = ac.count(B, n)
print("THE AUTHOR'S counter on the box's multiset: bad %d, sum 0 %d, outside %d" % (ar["bad"], ar["sum0"], ar["outside"]))
assert ar["bad"] == 836930 and ar["per"] == r["per"]
print("   per divisor the author's numbers of bad signings equal mine at all %d divisors" % len(ar["per"]))

# (b) further multisets
rng = random.Random(4117)
n2 = 3 ** 3 * 5 * 7 * 11
B2 = [rng.randrange(n2) for _ in range(22)]
hold("further 1: twenty-two random single elements on Z_10395 (seed 4117)", B2, n2)
# few classes modulo 5 and 7, pairs and singles, on Z_2835
n3 = 2835
base = [rng.randrange(n3) for _ in range(4)]
B3 = []
while len(B3) < 22:
    b = (rng.choice(base) + rng.choice([0, 567, 1134, 1701, 2268, 405, 810, 1215]) * rng.randrange(3)) % n3
    B3.append(b)
hold("further 2: twenty-two elements in few classes on Z_2835 (seed 4117)", B3, n3)
# the record reduced modulo 8505 (the text, part 3: 836928)
B4 = sorted(b % 8505 for b in B)
m4 = hold("further 3: the box's multiset reduced modulo 8505", B4, 8505)
print("   the text's number for it: 836928; mine: %d" % m4["bad"])
assert m4["bad"] == 836928
# R18a's Remark R22''' (1): cut from R18a's final text
ra = flat(EVEN + "round22/r18a/result.final.md")
k = ra.index("836930 is attained by a multiset that is not eleven pairs")
L3 = [int(x) for x in re.search(r"\[([0-9, ]+)\]", ra[k:]).group(1).split(",")]
assert len(L3) == 22
m5 = hold("further 4: the multiset of R18a's Remark R22''' (1), cut from its final text", L3, n)
print("   the text's number for it: 836930; mine: %d" % m5["bad"])
assert m5["bad"] == 836930
print("refrecord.py: done; every assertion held; %.1f s" % (time.time() - t0))

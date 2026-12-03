# U(r) for odd r, three ways of my own:
#  (L) from the plain listing (list-100.json), terms as fractions from the words of R's Statement 3, r <= 101;
#  (D) from a count by (q, s) (refcore.tally_dp), terms as fractions from the words, r <= RD (401);
#  (F) from the same count in integers, fast, for every odd r <= RMAX.
# Then the closed bounds of Statements 6 and 7 against U(r)/M(r), by cross-multiplication of integers.
import sys, time, json, re
from fractions import Fraction as Fr
from math import comb
from refcore import primes_from5, tally_dp, keys_of, M, T3

RMAX = int(sys.argv[1])
RD = 401
t0 = time.time()

# ---------- R's printed numbers, read from its line
rline = [l for l in open('/home/agent3/lean/lift-check/even/below/r/result.final.md') if l.startswith('U(m) for m = 5, 7')]
assert len(rline) == 1
mm = re.search(r'exact fractions\): ([0-9, ]+) \(from ([0-9, ]+) patterns\)', rline[0])
RU = [int(x) for x in mm.group(1).split(',')]
RN = [int(x) for x in mm.group(2).split(',')]
assert len(RU) == 18 and len(RN) == 18

# ---------- (L) the plain listing
J = json.load(open('list-100.json'))
TL = J['T']
tallyL = {tuple(int(x) for x in k.split(',')): c for k, c in J['tally'].items()}


def U_words(tally, r):
    """floor(2^r * sum of T3(e, r) over the patterns with need <= r), as R writes it; also the number of patterns."""
    tot = Fr(0); n = 0
    for (k, need), c in tally.items():
        if need <= r:
            tot += c * T3(k, r); n += c
    v = 2 ** r * tot
    return v.numerator // v.denominator, v.denominator, n


UL = {}
for r in range(5, TL + 2, 2):
    u, den, n = U_words(tallyL, r)
    assert den == 1
    UL[r] = (u, n)
okU = sum(1 for i, r in enumerate(range(5, 41, 2)) if UL[r][0] == RU[i])
okN = sum(1 for i, r in enumerate(range(5, 41, 2)) if UL[r][1] == RN[i])
print(f"(L) U(r) from the plain listing (kappa <= {TL}), fractions, odd r = 5..{TL+1}: no rounding at any r")
print(f"    against R's printed U(5..39): {okU} of 18 equal; R's numbers of patterns: {okN} of 18 equal")
print("    U(5..45) =", ", ".join(str(UL[r][0]) for r in range(5, 47, 2)))

# ---------- (D) count by (q, s), need <= RMAX
R = max(RMAX, RD)
ps = primes_from5(R)
tal = {}
npairs = 0
for q, s, one, multi in tally_dp(ps, lambda q: (R - q) // 2):
    npairs += 1
    if one:
        key = keys_of(q, s, False)
        assert key[1] <= R
        tal[key] = tal.get(key, 0) + one
    if multi:
        key = keys_of(q, s, True)
        if key[1] <= R:
            tal[key] = tal.get(key, 0) + multi
t1 = time.time()
print(f"(D) count by (q, s) for need <= {R}: {npairs} pairs, {len(tal)} keys, {t1-t0:.1f} s")
# against the listing: every key with kappa+ <= TL (complete in both), both ways
keysL = {k for k in tallyL if k[0] <= TL}
keysD = {k for k in tal if k[0] <= TL}
bad = [k for k in keysL | keysD if tallyL.get(k) != tal.get(k)]
print(f"    keys with kappa+ <= {TL}: listing {len(keysL)}, count {len(keysD)}, unequal {len(bad)}")
assert not bad
for (k, need) in tal:
    assert k <= need <= 2 * k - 3, (k, need)
print("    kappa+ <= need <= 2 kappa+ - 3 in every key: yes")

UD = {}
for r in range(5, RD + 1, 2):
    u, den, n = U_words(tal, r)
    assert den == 1
    UD[r] = u
    if r in UL:
        assert UL[r][0] == u, r
t2 = time.time()
print(f"    U(r) from the words (fractions), odd r = 5..{RD}; equal to (L) at every odd r <= {TL+1}; {t2-t1:.1f} s")

# ---------- (F) fast, integers
hmax = (R + 1) // 2
w = [0] * (R + 2)
byneed = {}
for (k, need), c in tal.items():
    w[k] += c
    byneed.setdefault(need, []).append((k, c))
Modd = [comb(2 * j + 1, j) for j in range(hmax + 1)]
wp = [w[k] << (k - 1) if k >= 1 else 0 for k in range(hmax + 2)]
U = {}
X = 0
marks = {}
tf = time.time()
for r in range(5, R + 1, 2):
    h = (r + 1) // 2
    X *= 4
    # the patterns with kappa+ = h leave the second sum: all of them were in it (need <= 2h - 3 = r - 2)
    X -= w[h] << (r - h)
    for need in (r - 1, r):
        for (k, c) in byneed.get(need, ()):
            assert k >= h + 1
            X += c << (r - k)
    A = 0
    for k in range(4, h + 1):
        if w[k]:
            A += wp[k] * Modd[h - k]
    U[r] = A + X
    if r in (401, 801, 1001, 2001, 3001, 4001, 6001, 8001, 10001):
        marks[r] = time.time() - tf
for r in range(5, RD + 1, 2):
    assert U[r] == UD[r], r
print(f"(F) U(r) in integers at every odd r = 5..{R}: equal to (D) at each of the {len(UD)} odd r <= {RD}")
print("    seconds of the sums up to r:", ", ".join(f"{r}: {s:.1f}" for r, s in sorted(marks.items())))

with open(f'u-own-{R}.tsv', 'w') as f:
    for r in range(5, R + 1, 2):
        m = M(r)
        f.write(f"{r}\t{U[r]}\t{(U[r] * 10**15) // m}\n")


def share(r, places=12):
    v = (U[r] * 10 ** places) // M(r)
    return f"0.{v:0{places}d}"


print("    U(r)/M(r), cut off: " + ", ".join(f"{r}: {share(r, 12)}" for r in (25, 39, 99, 199, 201, 401, 601, 1001, 2001, 3601, 3801, 4001, 6001, 10001) if r in U))

# ---------- the bounds
def le(r, a, b=Fr(0), c0=Fr(0)):
    """U/M <= c0 + a/r + b/r^2 ? exactly; returns (truth, room as a Fraction)."""
    bound = c0 + Fr(a) / r + Fr(b) / (r * r)
    sh = Fr(U[r], M(r))
    return sh <= bound, bound - sh


C0 = Fr(190110, 10 ** 6)
tests = [
    ("ubar = 0.190110 + 0.85/r", lambda r: le(r, Fr(85, 100), 0, C0), 201),
    ("0.190110 + 0.822/r", lambda r: le(r, Fr(822, 1000), 0, C0), 201),
    ("ubar2 = 0.1901091160 + 0.79342/r + 6.59/r^2", lambda r: le(r, Fr(79342, 10 ** 5), Fr(659, 100), Fr(1901091160, 10 ** 10)), 201),
]
for name, fn, r0 in tests:
    fails = []; least = None
    cnt = 0
    for r in range(r0, R + 1, 2):
        ok, room = fn(r); cnt += 1
        if not ok: fails.append(r)
        if least is None or room < least[0]: least = (room, r)
    print(f"[6] {name}: {cnt} odd r from {r0} to {R}; fails at {fails if fails else 'none'}; least room {float(least[0]):.4e} at r = {least[1]}")
# lower bound (iv)
fails = []; least = None; cnt = 0
for r in range(201, R + 1, 2):
    lo = Fr(1901091159, 10 ** 10) + Fr(79341, 10 ** 5) / (r + 2)
    room = Fr(U[r], M(r)) - lo; cnt += 1
    if room < 0: fails.append(r)
    if least is None or room < least[0]: least = (room, r)
print(f"[6] (iv) U/M >= 0.1901091159 + 0.79341/(r+2): {cnt} odd r from 201 to {R}; fails at {fails if fails else 'none'}; least room {float(least[0]):.4e} at r = {least[1]}")
# does (iv) hold at 199 (the proof gives r >= 199)?
r = 199
print(f"    (iv) at r = 199: {Fr(U[r], M(r)) >= Fr(1901091159, 10 ** 10) + Fr(79341, 10 ** 5) / (r + 2)}")

# Statement 7
print("[7] (a) first bound 0.190110 + 1.2143/r, (a) second bound 0.190110 + 0.80/r + 10.4/r^2, odd r from 5 to 199:")
f1 = [r for r in range(5, 200, 2) if not le(r, Fr(12143, 10 ** 4), 0, C0)[0]]
f2 = [r for r in range(5, 200, 2) if not le(r, Fr(80, 100), Fr(104, 10), C0)[0]]
print(f"    first fails exactly at r = {f1}")
print(f"    second fails exactly at r = {f2}")
l1 = min((le(r, Fr(12143, 10 ** 4), 0, C0)[1], r) for r in range(25, 200, 2))
l2 = min((le(r, Fr(80, 100), Fr(104, 10), C0)[1], r) for r in range(25, 200, 2))
print(f"    on 25..199: least room of the first {float(l1[0]):.4e} at {l1[1]}, of the second {float(l2[0]):.4e} at {l2[1]}")
if R > 199:
    l1 = min((le(r, Fr(12143, 10 ** 4), 0, C0)[1], r) for r in range(25, R + 1, 2))
    l2 = min((le(r, Fr(80, 100), Fr(104, 10), C0)[1], r) for r in range(25, R + 1, 2))
    f1b = [r for r in range(25, R + 1, 2) if not le(r, Fr(12143, 10 ** 4), 0, C0)[0]]
    f2b = [r for r in range(25, R + 1, 2) if not le(r, Fr(80, 100), Fr(104, 10), C0)[0]]
    print(f"    on 25..{R} ({len(range(25, R + 1, 2))} sizes): first fails at {f1b if f1b else 'none'}, second at {f2b if f2b else 'none'}; least rooms {float(l1[0]):.4e} at {l1[1]}, {float(l2[0]):.4e} at {l2[1]}")
mx1 = max((r * (Fr(U[r], M(r)) - C0), r) for r in range(25, 200, 2))
mx2 = max((r * r * (Fr(U[r], M(r)) - C0 - Fr(80, 100) / r), r) for r in range(25, 200, 2))
print(f"    largest r(U/M - 0.190110) on 25..199: {float(mx1[0]):.7f} at {mx1[1]}; largest r^2(U/M - 0.190110 - 0.80/r): {float(mx2[0]):.5f} at {mx2[1]}")
print("[7] (b):")
for r0, c in ((39, Fr(9928, 10 ** 4)), (51, Fr(9246, 10 ** 4)), (75, Fr(8727, 10 ** 4)), (101, Fr(8494, 10 ** 4)), (151, Fr(8292, 10 ** 4))):
    fl = [r for r in range(r0, R + 1, 2) if not le(r, c, 0, C0)[0]]
    lr = min((le(r, c, 0, C0)[1], r) for r in range(r0, R + 1, 2))
    at_r0 = float(r0 * (Fr(U[r0], M(r0)) - C0))
    prev = float((r0 - 2) * (Fr(U[r0 - 2], M(r0 - 2)) - C0))
    print(f"    r0 = {r0}, c = {float(c)}: fails on {r0}..{R} at {fl if fl else 'none'}; least room {float(lr[0]):.3e} at {lr[1]}; r0(U/M - 0.190110) = {at_r0:.6f}; at r0 - 2 it is {prev:.6f} ({'holds' if le(r0 - 2, c, 0, C0)[0] else 'fails'} there)")
print("[7] (d): U(13)/M(13) =", f"{float(Fr(U[13], M(13))):.6f}", "; 0.190110 + 1.2143/13 =", f"{float(C0 + Fr(12143, 10**4) / 13):.6f}")

# rises
up = [r for r in range(7, R + 1, 2) if Fr(U[r], M(r)) > Fr(U[r - 2], M(r - 2))]
eq = [r for r in range(7, R + 1, 2) if Fr(U[r], M(r)) == Fr(U[r - 2], M(r - 2))]
up2 = [r for r in range(7, R + 1, 2) if r * (Fr(U[r], M(r)) - C0) > (r - 2) * (Fr(U[r - 2], M(r - 2)) - C0)]
print(f"U/M larger than at r - 2: r = {up}; equal: r = {eq}; r(U/M - 0.190110) larger than at r - 2: r = {up2}  (odd r from 7 to {R})")
for r in (25, 199, 201, 401, 2001, 3801, 10001):
    if r in U:
        print(f"    r(U/M - 0.190110) at {r}: {float(r * (Fr(U[r], M(r)) - C0)):.6f}")
print(f"all {time.time()-t0:.1f} s")

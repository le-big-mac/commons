# NUM-A: the numbers of Statements 1 to 7 of O23, recomputed from the text's definitions.
import sys
from math import comb
from functools import lru_cache
from itertools import combinations_with_replacement

# ---- the lists of Statement 1, "The numbers" (typed from the TEXT, part 1) ----
OM5 = [None, 0, 2, 0, 6, 2, 20, 6, 70, 20, 254, 70, 932, 252, 3466, 924, 13006, 3432, 49164]   # omega(1..18), powers of 5
OMA = [None, 0, 2, 0, 6, 2, 20, 8, 70, 26, 254, 92, 932, 330, 3466]                           # omega(1..14), all prime to 3
N5_TEXT = [0, 3, 1, 10, 3, 35, 10, 127, 35, 466, 126, 1733, 462, 6503, 1716, 24582]           # n(2..17)
NA_TEXT = [0, 3, 1, 10, 4, 35, 13, 127, 46, 466, 165, 1733]                                   # n(2..13)


def om5(u):
    return OM5[u]


def oma(u):
    return OMA[u]


def n5(r):
    return OM5[r + 1] // 2


def na(r):
    return OMA[r + 1] // 2


assert [n5(r) for r in range(2, 18)] == N5_TEXT, [n5(r) for r in range(2, 18)]
assert [na(r) for r in range(2, 14)] == NA_TEXT, [na(r) for r in range(2, 14)]
print("n lists equal floor(omega(r+1)/2): ok")
# the sums the text names for omega
assert OM5[10] == 252 + 2 and OM5[12] == 924 + 8 and OM5[14] == 3432 + 34 and OM5[16] == 12870 + 136 and OM5[18] == 48620 + 544
assert comb(10, 5) == 252 and comb(12, 6) == 924 and comb(14, 7) == 3432 and comb(16, 8) == 12870 and comb(18, 9) == 48620
print("omega(10,12,14,16,18) = C(u,u/2) + nu'(u) with 2, 8, 34, 136, 544: ok")


def parts_exact(n, k, mn=1, mx=None):
    """partitions of n into exactly k parts, each >= mn, non-increasing."""
    if mx is None:
        mx = n
    if k == 0:
        if n == 0:
            yield ()
        return
    for first in range(min(mx, n - mn * (k - 1)), mn - 1, -1):
        if first * k < n:
            break
        for rest in parts_exact(n - first, k - 1, mn, first):
            yield (first,) + rest


def parts_any(n, mn=1, mx=None):
    if mx is None:
        mx = n
    if n == 0:
        yield ()
        return
    for first in range(min(mx, n), mn - 1, -1):
        for rest in parts_any(n - first, mn, first):
            yield (first,) + rest


def prod(xs):
    p = 1
    for x in xs:
        p *= x
    return p


# ---- Tool 2''': phi ----
def phi7(shape):
    """q = 7, the powers of 5."""
    assert len(shape) == 7
    if 1 in shape:
        return 2 * prod(n5(r) for r in shape if r >= 2)
    c = sum(1 for r in shape if r == 2)
    if c == 0:
        s = tuple(sorted(shape, reverse=True))
        if s == (3,) * 7:
            return 2 * 3 ** 7 + 2
        if s == (4,) + (3,) * 6:
            return (2 * 3 ** 6 + 2) * 3
        if s == (5,) + (3,) * 6:
            return 2 * 10 * 3 ** 6 + 2 * 5
        if s == (4, 4) + (3,) * 5:
            return (2 * 3 ** 5 + 2) * 3 * 3
        raise ValueError(shape)
    w = prod(om5(r + 2) // 2 for r in shape if r >= 3)
    if 3 in shape:
        return 2 * w
    return 2 * w + 2 ** c * w


def phi_big(q):
    def f(shape):
        assert len(shape) == q
        if 1 in shape:
            return 2 * prod(na(r) for r in shape if r >= 2)
        s = tuple(sorted(shape, reverse=True))
        assert q == 11, (q, shape)
        if s == (2,) * 11:
            return 2 + 2 ** 11
        if s == (3,) + (2,) * 10:
            return 2
        raise ValueError(shape)
    return f


def shapes(q, k, maxtotal):
    """full-group shapes with k elements (q parts >= 1) that can occur among at most maxtotal elements."""
    for s in parts_exact(k, q):
        yield s


def make_W(q, omega, phi, m):
    """W(R) of Tool 2''' by its definition; returns dict R -> (value, witness)."""
    best = {}
    for k in range(1, m + 1):
        try:
            b = (omega(k), ('U', k))
        except IndexError:
            b = (-1, None)
        if b[0] is None:
            b = (-1, None)
        if k >= q:
            for s in parts_exact(k, q):
                try:
                    v = phi(s)
                except (ValueError, IndexError, AssertionError):
                    continue
                if v > b[0]:
                    b = (v, ('G', s))
        best[k] = b
    W = {0: (1, ())}
    for R in range(1, m + 1):
        bb = (-1, None)
        for k in range(1, R + 1):
            if best[k][0] < 0:
                continue
            v = best[k][0] * W[R - k][0]
            if v > bb[0]:
                bb = (v, (best[k][1],) + W[R - k][1])
        W[R] = bb
    return W


def level_table(q, omega, phi, m, W):
    rows = []
    for k in range(q, m + 1):
        R = m - k
        for s in parts_exact(k, q):
            try:
                v = phi(s)
            except (ValueError, IndexError):
                print("   (no phi for shape", s, "with R =", R, ")")
                continue
            rows.append((v * W[R][0], s, R, v, W[R][0]))
    rows.sort(key=lambda t: (-t[0], t[1]))
    return rows


def show(rows, k=8):
    return "; ".join("%d at (%s; %d)" % (r[0], r[1], r[2]) for r in rows[:k])


for m in (23, 22):
    print()
    print("=========== m = %d ===========" % m)
    W7 = make_W(7, om5, phi7, m)
    print("W_7(R), powers of 5, R = 0..%d:" % (m - 7), [W7[R][0] for R in range(0, m - 6)])
    for R in range(0, m - 6):
        w = W7[R][1]
        if any(x[0] == 'G' for x in w):
            print("   W_7(%d) = %d uses a further full group: %s" % (R, W7[R][0], w))
    # which W(R) would differ if further full groups were left out
    W7n = make_W(7, om5, lambda s: (_ for _ in ()).throw(ValueError()), m)
    print("   W_7 without further full groups differs at R =", [R for R in range(0, m - 6) if W7n[R][0] != W7[R][0]])
    rows7 = level_table(7, om5, phi7, m, W7)
    single = [r for r in rows7 if 1 in r[1]]
    nosingle = [r for r in rows7 if 1 not in r[1]]
    print("level of 7, phi(G)*W(R), full group WITH a single element, top:", show(single, 10))
    print("level of 7, phi(G)*W(R), full group WITHOUT a single element, top:", show(nosingle, 8))
    print("   phi of the shapes without a subclass of two:", [(s, phi7(s)) for s in [(3,) * 7, (4,) + (3,) * 6, (5,) + (3,) * 6, (4, 4) + (3,) * 5] if sum(s) <= m])
    if m == 23:
        ROWS7_23, W7_23 = rows7, W7
    else:
        ROWS7_22, W7_22 = rows7, W7
    for q in (11, 13, 17, 19, 23):
        if q > m:
            continue
        ph = phi_big(q)
        Wq = make_W(q, oma, ph, m - q) if m - q >= 1 else {0: (1, ())}
        if 0 not in Wq:
            Wq[0] = (1, ())
        rows = level_table(q, oma, ph, m, Wq)
        print("level of %d (all divisors prime to 3): top:" % q, show(rows, 6))
        if q == 11:
            print("   W_11(R), R = 0..%d:" % (m - 11), [Wq[R][0] for R in range(0, m - 10)])
            for R in range(0, m - 10):
                if any(x[0] == 'G' for x in Wq[R][1]):
                    print("   W_11(%d) = %d uses a further full group: %s" % (R, Wq[R][0], Wq[R][1]))
            for r in rows:
                if 1 not in r[1]:
                    print("   no single element:", r)
            # two full groups: G with a further full group (1^11) or (2,1^10)
            for r in rows:
                if r[2] >= 11:
                    g1 = [(s1, ph(s1), Wq[r[2] - sum(s1)][0]) for k1 in range(11, r[2] + 1) for s1 in parts_exact(k1, 11)]
                    print("   G = %s with R = %d: phi = %d, W = %d; a second full group inside R: %s" % (r[1], r[2], r[3], r[4], g1))

# ---- Lemma L23 (c): upper7 ----
print()
print("=========== Lemma L23 (c): upper7 for twenty-three elements ===========")
W7 = W7_23


@lru_cache(None)
def P7(R, need7):
    """largest product of W_7 over the partitions of R; need7: some part must be >= 7."""
    best = -1
    for p in parts_any(R):
        if need7 and (not p or max(p) < 7):
            continue
        v = prod(W7[r][0] for r in p)
        best = max(best, v)
    return best if best >= 0 else 0


up_raw, up_c7 = [], []
for k in range(7, 24):
    R = 23 - k
    for s in parts_exact(k, 7):
        base = prod(W7[r][0] for r in s)
        up_raw.append((base * P7(R, False), s, R))
        if max(s) >= 7:
            up_c7.append((base * P7(R, False), s, R))
        else:
            up_c7.append((base * P7(R, True), s, R))
up_raw.sort(key=lambda t: (-t[0], t[1]))
up_c7.sort(key=lambda t: (-t[0], t[1]))
print("upper7 by the formula of Statement 2 (c), top:", show(up_raw, 8))
print("upper7 put to 0 unless some class modulo 7^l has seven elements, top:", show(up_c7, 8))
UP_RAW = {(s, R): v for v, s, R in up_raw}
UP_C7 = {(s, R): v for v, s, R in up_c7}

# ---- Lemma B23 (B7): first level + second level ----
print()
print("=========== Lemma B23 (B7): phi(G)*W(R) + upper7 ===========")
for name, UP in (("formula as stated", UP_RAW), ("0 unless a class of seven", UP_C7)):
    tot = [(r[0] + UP[(r[1], r[2])], r[1], r[2], r[0], UP[(r[1], r[2])]) for r in ROWS7_23]
    tot.sort(key=lambda t: (-t[0], t[1]))
    print("[upper7: %s]" % name)
    print("  top with a single element:", "; ".join("%d at (%s; %d)" % (t[0], t[1], t[2]) for t in [t for t in tot if 1 in t[1]][:8]))
    print("  top without a single element:", "; ".join("%d = %d + %d at (%s; %d)" % (t[0], t[3], t[4], t[1], t[2]) for t in [t for t in tot if 1 not in t[1]][:6]))
    print("  top where the second level adds:", "; ".join("%d = %d + %d at (%s; %d)" % (t[0], t[3], t[4], t[1], t[2]) for t in [t for t in tot if t[4] > 0][:6]))
    print("  structures above 34320:", [(t[0], t[1], t[2]) for t in tot if t[0] > 34320])
    print("  structures above 30000:", [(t[0], t[1], t[2]) for t in tot if t[0] > 30000])
    oth = [t for t in tot if not (t[2] == 0 and 1 in t[1])]
    print("  largest among the structures that are NOT (one full group with a single element holding all 23):", oth[0][:3], "; next:", oth[1][:3])
    r0 = [t for t in tot if t[2] > 0]
    print("  largest with R > 0:", r0[0][:3], r0[1][:3])


# ---- Tool 1 numbers ("q equal sums") ----
def group_poly(shape):
    """dict s -> number of patterns on the full group with all subclass sums equal to s."""
    par = shape[0] % 2
    if any(r % 2 != par for r in shape):
        return {}
    mn = min(shape)
    d = {}
    for s in range(-mn, mn + 1):
        if (s - par) % 2:
            continue
        d[s] = prod(comb(r, (r + s) // 2) for r in shape)
    return d


def pure_table(q, m, outside):
    """the number of every structure (a multiset of full-group shapes; R other elements):
    sum over (s_G) [with sum != 0 if outside] of the product of the patterns, times C(R, R/2)."""
    shp = []
    for k in range(q, m + 1):
        for s in parts_exact(k, q):
            gp = group_poly(s)
            if gp:
                shp.append((k, s, gp))
    rows = []

    def rec(start, used, groups, poly):
        R = m - used
        if groups:
            if R % 2 == 0:
                tot = sum(v for s, v in poly.items() if (s != 0 or not outside))
                rows.append((tot * comb(R, R // 2), tuple(g for g in groups), R))
        for i in range(start, len(shp)):
            k, s, gp = shp[i]
            if used + k > m:
                continue
            np_ = {}
            for a, va in poly.items():
                for b, vb in gp.items():
                    np_[a + b] = np_.get(a + b, 0) + va * vb
            rec(i, used + k, groups + [s], np_)

    rec(0, 0, [], {0: 1})
    rows.sort(key=lambda t: (-t[0], t[1]))
    return rows


def showp(rows, k=8):
    return "; ".join("%d at (%s; %d)" % (r[0], r[1], r[2]) for r in rows[:k])


print()
print("=========== Tool 1 numbers ===========")
t5_23 = pure_table(5, 23, False)
print("5, twenty-three elements (any sum), top:", showp(t5_23, 8))
t5_22 = pure_table(5, 22, True)
print("5, twenty-two elements, outside sum 0, top:", showp(t5_22, 8))
t7_22 = pure_table(7, 22, True)
print("7, twenty-two elements, outside sum 0, top:", showp(t7_22, 8))
t7_23 = pure_table(7, 23, False)
print("7, twenty-three elements (any sum), top:", showp(t7_23, 8))

# ---- Lemma C23 (a) ----
print()
print("=========== Lemma C23 (a): seven equal sums, one full group with a single element, 23 elements ===========")
c23 = []
for s in parts_exact(23, 7):
    if 1 not in s:
        continue
    if all(r % 2 == 1 for r in s):
        v = prod(comb(r, (r + 1) // 2) for r in s) + prod(comb(r, (r - 1) // 2) for r in s)
    else:
        v = 0
    c23.append((v, s))
c23.sort(key=lambda t: (-t[0], t[1]))
print("all nonzero, in order:", [(v, s) for v, s in c23 if v > 0])
print("2*3*C(11,6) =", 2 * 3 * comb(11, 6), "; (12,2,1^5):", group_poly((12, 2, 1, 1, 1, 1, 1)), "; (11,3,1^5):", sum(group_poly((11, 3, 1, 1, 1, 1, 1)).values()))

# ---- Lemma N22c ----
print()
print("=========== Lemma N22c ===========")
OMP = {}
for u in range(1, 19):
    if u % 2 == 1:
        OMP[u] = OM5[u]
    elif u <= 8:
        OMP[u] = 0
OMP[10], OMP[12], OMP[14] = 2, 8, 34
tb = []
for k in range(5, 12):
    for p in parts_exact(22, k, 2):
        v = 0
        for i, c0 in enumerate(p):
            v += OMP[c0] * prod(OM5[c] for j, c in enumerate(p) if j != i)
        tb.append((v, p))
tb.sort(key=lambda t: (-t[0], t[1]))
print("tb over the partitions of 22 into at least five parts of at least 2: top:", tb[:8], "; number of partitions:", len(tb), "; largest part met:", max(max(p) for v, p in tb))


@lru_cache(None)
def Omega(R, odd):
    best = -1
    for p in parts_any(R):
        if odd and not any(x % 2 for x in p):
            continue
        best = max(best, prod(OM5[x] for x in p))
    return best if best >= 0 else 0


def tt(r, s):
    if r == 3:
        return 1 if s != 0 else 0
    if r in (4, 6):
        return min(OM5[r + 2] // 2, comb(r, (r + abs(s)) // 2))
    return OM5[r + 2] // 2


OM2 = {8: 1, 10: 4}
ns = []
for k in range(14, 23):
    R = 22 - k
    for sh in parts_exact(k, 7, 2):
        c = sum(1 for r in sh if r == 2)
        T = [r for r in sh if r >= 3]
        if c == 0:
            if sh == (3,) * 7:
                v = 0
                det = "(3^7) and one further element: none"
            elif sh == (4,) + (3,) * 6:
                v = 4380
                det = "(N7)"
            else:
                raise ValueError(sh)
        else:
            v2 = 2 * prod(tt(r, 2) for r in T) * Omega(R, False)
            if any(r % 2 for r in sh):
                v0 = 2 ** c * prod(tt(r, 0) for r in T) * Omega(R, False)
            else:
                vi = 2 ** c * prod(tt(r, 0) for r in T) * Omega(R, True)
                vii = 0
                for i, r0 in enumerate(T):
                    if r0 in OM2:
                        vii += OM2[r0] * prod(tt(r, 0) for j, r in enumerate(T) if j != i)
                vii *= 2 ** c * Omega(R, False)
                v0 = vi + vii
            v = v2 + v0
            det = "s=+-2: %d, s=0: %d" % (v2, v0)
        ns.append((v, sh, R, det))
ns.sort(key=lambda t: (-t[0], t[1]))
print("nosingle7_out22 by the rule of the proof, top:")
for t in ns[:8]:
    print("   ", t)
print("Omega(R), R = 0..8:", [Omega(R, False) for R in range(9)], "; Omega_odd:", [Omega(R, True) for R in range(9)])
sing22 = [r for r in ROWS7_22 if 1 in r[1]]
print("m = 22, level of 7, a full group with a single element: top:", show(sing22, 5))

# ---- the sums ----
print()
print("=========== sums ===========")
chk = [
    ("4490", 3466 + 932 + 70 + 20 + 2, 4490),
    ("237866", 184756 + 48620 + 4490, 237866),
    ("228264", 184756 + 39018 + 4490, 228264),
    ("199514", 145860 + 49164 + 4490, 199514),
    ("705432", 2 * comb(21, 11), 705432),
    ("184756", 2 * comb(19, 10), 184756),
    ("48620", 2 * comb(17, 9), 48620),
    ("5002", 3 * 512 + 3466, 5002),
    ("432", 330 + 92 + 8 + 2, 432),
    ("5434", 5002 + 432, 5434),
    ("3204", 2772 + 432, 3204),
    ("9932", 7692 + 2240, 9932),
    ("13140", 3 * 4380, 13140),
    ("23504", 9932 + 13140 + 432, 23504),
    ("904946", 705432 + 199514, 904946),
    ("928450", 904946 + 23504, 928450),
    ("936492", 705432 + 184756 + 38610 + 4490 + 3204, 936492),
    ("227856", 184756 + 38610 + 4490, 227856),
    ("934432", 705432 + 184756 + 34320 + 4490 + 5434, 934432),
    ("42152", 947098 - 904946, 42152),
    ("31546", 936492 - 904946, 31546),
    ("10608", 947100 - 936492, 10608),
    ("146", 936492 - 936346, 146),
    ("146 parts", (3466 - 3432) + (932 - 924) + (330 - 252) + (92 - 70) + (8 - 6) + (2 - 0), 146),
    ("936346 by least divisor", 705432 + 184756 + 38610 + 3432 + 924 + 70 + 20 + 2 + 2772 + 252 + 70 + 6, 936346),
    ("947100 by least divisor", 705432 + 184756 + 48620 + 3432 + 924 + 70 + 20 + 2 + 3432 + 252 + 70 + 70 + 6 + 14, 947100),
    ("237838", 184756 + 48620 + 3432 + 924 + 70 + 20 + 2 + 14, 237838),
    ("758570", 705432 + 48620 + 3432 + 924 + 70 + 20 + 2 + 70, 758570),
    ("894964", 705432 + 184756 + 3432 + 924 + 70 + 20 + 2 + 252 + 70 + 6, 894964),
    ("53654", 49164 + 4490, 53654),
    ("614456", 53654 + 560802, 614456),
    ("53110", 48620 + 4490, 53110),
    ("758974", 705432 + 53110 + 432, 758974),
    ("43508", 39018 + 4490, 43508),
    ("1968", 1536 + 432, 1968),
    ("750908", 705432 + 43508 + 1968, 750908),
    ("189246", 184756 + 4490, 189246),
    ("750048", 189246 + 560802, 750048),
    ("895110", 705432 + 189246 + 432, 895110),
    ("150350", 145860 + 4490, 150350),
    ("10364", 9932 + 432, 10364),
    ("866146", 705432 + 150350 + 10364, 866146),
    ("936390", 705432 + 184756 + 38610 + (3466 + 932) + (2772 + 330 + 92), 936390),
    ("913152 = (O2) with 8206", 904946 + 8206, 913152),
]
bad = [(n, a, b) for n, a, b in chk if a != b]
print("sums checked:", len(chk), "; differing:", bad)

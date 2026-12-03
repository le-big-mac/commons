# Second look: every number that the revision added, by my rule functions (rlib_c / lazy_c, unchanged since the first look).
import sys, re, hashlib
from fractions import Fraction as F
from lazy_c import *
from rlib_c import B_GIVEN
B = '/home/agent3/lean/lift-check/even/below/'
path = B + 't200/numbers-200-circ.tsv'
T = TabLazy(path)
K = T.K
def up(fr, p=6):
    q = -((-fr.numerator * 10 ** p) // fr.denominator)
    return '%d.%0*d' % (q // 10 ** p, p, q % 10 ** p)
def dn(fr, p=6):
    q = fr.numerator * 10 ** p // fr.denominator
    return '%d.%0*d' % (q // 10 ** p, p, q % 10 ** p)
def share(m, sp):
    if m % 2 == 0:
        k, num = T.even_row(m, sp)
        return F(T.NP[m] + num, T.M[m])
    k, num, osn = T.odd_row(m, sp)
    assert osn == num or k in ('O2', 'O3', 'O5')
    return F(T.NU[m] + num, T.M[m])

# ---- (1) test 9: single rows
text9 = {20000: ('0.191902', '0.196992'), 30000: ('0.214136', '0.213459'), 40000: ('0.214113', '0.213295'), 60000: ('0.214089', '0.213131'), 100000: ('0.214071', '0.213000'),
         20001: ('0.371998', '0.376775'), 30001: ('0.394199', '0.394057'), 40001: ('0.394163', '0.394022'), 60001: ('0.394127', '0.393987'), 100001: ('0.394098', '0.393958')}
ndiff = 0; far = {}
for m in sorted(text9):
    if m % 2 == 0:
        rows = [(m - 214, 201, 13), (m - 202, 191, 11)]
    else:
        rows = [(m - 214, 202, 12), (m - 202, 190, 12)]
    vals = [share(m, sp) for sp in rows]
    far[m] = vals
    got = tuple(up(v) for v in vals)
    ok = got == text9[m]
    if not ok: ndiff += 1
    est = F(239028, 10 ** 6) if m % 2 == 0 else F(499779, 10 ** 6)
    assert all(v <= est for v in vals)
    print('test 9, m = %d: rows %s: %s %s  text: %s  %s' % (m, rows, got[0], got[1], text9[m], 'equal' if ok else 'DIFFER'))
print('test 9 single rows: 20 numbers formed; sizes whose pair differs from the text: %d; each at most the estimate of its case: asserted' % ndiff)

# ---- (2) the blocks of 900 rows at 30000 and 30001
for m in (30000, 30001):
    cnt = 0; best = None; second = None
    for t in range(201, 231):
        for z in range(2, 42):
            y = t - z
            sp = (m - t, y, z)
            par = [v % 2 for v in sp]
            if m % 2 == 0:
                if sum(par) != 2: continue
            else:
                if sum(par) != 1: continue
            cnt += 1
            v = share(m, sp)
            if best is None or v > best[0]:
                second = best; best = (v, sp)
            elif second is None or v > second[0]:
                second = (v, sp)
    print('block at %d: rows of mixed parity with 201..230 in the two small classes, the smaller 2..41: %d; largest %s at %s; second %s at %s'
          % (m, cnt, up(best[0]), best[1], up(second[0]), second[1]))

# ---- (3) rows (a, c, 1), a, c odd, with the bound for S' alone; and referee l2ba's hand estimate
kap = max(F(T.NP[r], T.Z[r]) for r in range(2, 201, 2))
kr = [r for r in range(2, 201, 2) if F(T.NP[r], T.Z[r]) == kap]
print('largest NP(r)/Z(r), even r <= 200: %s (rounded up; down %s) at %s' % (up(kap), dn(kap), kr))
KAP = F(23338, 10 ** 6)
assert kap <= KAP and K.nu <= KAP
def ac1(m):
    out = []
    for c in range(1, (m - 1) // 2 + 1, 2):
        a = m - 1 - c
        assert a % 2 == 1 and a >= c
        S = T.Sprime(a, c, 1)
        k, num, osn = T.odd_row(m, (a, c, 1))
        out.append((a, c, S, osn))
    return out
rows = 0; above = 0; best = None; hand_fail = 0; clause_smaller = 0
for m in range(201, 602, 2):
    Mm = T.M[m]; NUm = T.NU[m]
    for a, c, S, osn in ac1(m):
        rows += 1
        v = F(NUm + S, Mm)
        if 20 * (NUm + S) > 11 * Mm: above += 1
        if best is None or v > best[0]: best = (v, m, (a, c, 1))
        if osn < S: clause_smaller += 1
        h1 = 4 * T.NP[m - 1] + T.NP[a + 1] * T.M[c]
        h2 = KAP * (3 + F(2, m)) * Mm
        if not (S <= h1 <= h2 and F(NUm, Mm) + KAP * (3 + F(2, m)) < F(27, 100)): hand_fail += 1
print('rows (a, c, 1), a, c odd, odd m 201..601: %d rows; NU(m) + S\' above 11/20: %d; largest %s at %s of %d; rows where the clause of (O6) gives less than S\' alone: %d'
      % (rows, above, up(best[0]), best[2], best[1], clause_smaller))
print('referee l2ba\'s estimate on these rows: S\' <= 4 NP(m-1) + NP(a+1) M(c) <= 0.023338 (3 + 2/m) M(m), and NU(m)/M(m) + 0.023338 (3 + 2/m) < 0.27: rows where a step fails: %d of %d' % (hand_fail, rows))
for m in (201, 601, 2001, 10001, 100001):
    Mm = T.M[m]; NUm = T.NU[m]
    if m <= 10001:
        lst = ac1(m)
    else:
        lst = []
        for c in (1, 3, 5, 25, 199, 201, 49999):
            a = m - 1 - c
            S = T.Sprime(a, c, 1); k, num, osn = T.odd_row(m, (a, c, 1)); lst.append((a, c, S, osn))
    bS = max(lst, key=lambda r: r[2]); bh = max(lst, key=lambda r: 4 * T.NP[m - 1] + T.NP[r[0] + 1] * T.M[r[1]])
    okk = all(r[2] <= 4 * T.NP[m - 1] + T.NP[r[0] + 1] * T.M[r[1]] <= KAP * (3 + F(2, m)) * Mm for r in lst)
    print('  m = %d (%d rows%s): largest exact NU + S\' %s at (%d,%d,1) [its (O6) number with the clause %s]; largest NU + 4NP(m-1) + NP(a+1)M(c) %s at c = %d; NU/M + 0.023338(3 + 2/m) = %s; chain holds on every row formed: %s'
          % (m, len(lst), '' if m <= 10001 else ', a sample', up(F(NUm + bS[2], Mm)), bS[0], bS[1], up(F(NUm + bS[3], Mm)),
             up(F(NUm + 4 * T.NP[m - 1] + T.NP[bh[0] + 1] * T.M[bh[1]], Mm)), bh[1], up(F(NUm, Mm) + KAP * (3 + F(2, m))), okk))

# ---- (4) the pairs of odd classes: the plan's formula with the ratios of each class, 1/4 for the even class
W, V, U = K.W, K.V, K.U
def wv(r):
    if r == 'L': return W, V
    return F(T.b[r], T.M[r]), F(T.os[r], T.M[r])
def const(y, z):
    wy, vy = wv(y); wz, vz = wv(z)
    return (wy * wz + wy * vz + vy * wz - vy * vz) / 2 + U * wy * wz
pairs = []
odd = list(range(3, 200, 2))
for i, z in enumerate(odd):
    for y in odd[i:]:
        if y + z >= 202: pairs.append((y, z))
ntab = len(pairs)
pairs += [('L', z) for z in odd]
pairs.append(('L', 'L'))
vals = sorted(((const(y, z), (y, z)) for y, z in pairs), reverse=True, key=lambda t: t[0])
ab = [(up(v), p) for v, p in vals if v > F(69, 100)]
print('pairs of odd classes: %d of two table sizes with at least 202 together, %d of a class above 200 with a table size, 1 of two above 200: %d in all; above 0.69: %d %s; largest %s (down %s); two above 200: %s = %s'
      % (ntab, len(odd), len(pairs), len(ab), ab, up(vals[0][0]), dn(vals[0][0]), const('L', 'L'), up(const('L', 'L'))))
print('largest among the pairs of two table sizes: %s at %s' % (up(max((const(y, z), (y, z)) for y, z in pairs[:ntab])[0]), max((const(y, z), (y, z)) for y, z in pairs[:ntab])[1]))
print('the plan\'s formula with U = 0.2531: %s (down %s); with U = 1/4: %s' % (up((W * W + 2 * W * V - V * V) / 2 + F(2531, 10000) * W * W), dn((W * W + 2 * W * V - V * V) / 2 + F(2531, 10000) * W * W), (W * W + 2 * W * V - V * V) / 2 + U * W * W))

# ---- (5) limits of four families (my own arithmetic: R -> 1, ubar -> 0.190110, (R6'') -> infinity; not a proof)
uinf = K.ua
def lim_even(y, z):
    t = y + z; NPt = T.NP[t]
    def k(s): return min(F(1), F(T.M[s] + NPt // 2, 2 ** s))
    return K.nu + uinf * min(k(z), k(y)) + F(T.PP(y, z), 2 ** t) + U * F(T.b[y] * T.b[z], 2 ** t), k(y), k(z)
def lim_odd(y, z):
    t = y + z; NPt = T.NP[t]
    def k(s): return min(F(1), F(T.M[s] + NPt // 2, 2 ** s))
    return uinf + uinf * min(k(z), k(y)) + W * F(T.b[y] * T.b[z], 2 ** t), k(y), k(z)
for (y, z), col in (((201, 13), 0), ((191, 11), 1)):
    L, ky, kz = lim_even(y, z)
    seq = [far[m][col] for m in (30000, 40000, 60000, 100000)]
    print('even family (m - %d, %d, %d): limit by my arithmetic %s (down %s); k_y = %s, k_z = %s; rows at 30000, 40000, 60000, 100000: %s; each above the limit: %s; falling: %s; row at 100000 minus limit: %s'
          % (y + z, y, z, up(L), dn(L), up(ky), up(kz), [up(v) for v in seq], all(v > L for v in seq), all(seq[i] > seq[i + 1] for i in range(3)), up(seq[-1] - L)))
for (y, z), col in (((202, 12), 0), ((190, 12), 1)):
    L, ky, kz = lim_odd(y, z)
    seq = [far[m][col] for m in (30001, 40001, 60001, 100001)]
    print('odd family (m - %d, %d, %d): limit by my arithmetic %s (down %s); k_y = %s, k_z = %s; rows at 30001, 40001, 60001, 100001: %s; each above the limit: %s; falling: %s; row at 100001 minus limit: %s'
          % (y + z, y, z, up(L), dn(L), up(ky), up(kz), [up(v) for v in seq], all(v > L for v in seq), all(seq[i] > seq[i + 1] for i in range(3)), up(seq[-1] - L)))

# ---- (6) the seventeen numbers against T24's final "Given", and the text's two printings
flat = lambda p: open(p).read().replace('\n', ' ')
t24 = flat(B + '../round24e/t24/result.final.md')
mm = re.findall(r'\*\*b\(r\)\*\* = ([0-9, ]+) for r = 1, …, 23', t24)
assert len(mm) == 1
b24 = [int(v) for v in mm[0].split(',')]
assert len(b24) == 23
rev = flat(B + 'l2b/result.as-at-second-look.md')
lists = re.findall(r'b\(1\), …, b\(17\) = ([0-9, ]+)', rev)
print('T24 final "Given": b(1..23) found once; the first seventeen: %s' % b24[:17])
print('printings of "b(1), …, b(17) = ..." in the revised text: %d; each equal to T24\'s first seventeen: %s; equal to the numbers my programs took: %s'
      % (len(lists), [[int(v) for v in l.strip(' ,').split(',')] == b24[:17] for l in lists], b24[:17] == B_GIVEN))

# ---- (7) the hashes that the revised text names
files = ['r/result.final.md', 't200/result.final.md', 'n1/result.final.md', 'l1/result.final.md', 't200/numbers-200-circ.tsv', 't200/numbers-200-star.tsv',
         't200/inputs200.out', 'l2b/result.as-returned.md', 'l2b/result.as-at-second-look.md', 't200/u-odd.tsv', '../round24e/t24/result.final.md']
hs = {f: hashlib.sha256(open(B + f, 'rb').read()).hexdigest() for f in files}
toks = sorted(set(re.findall(r'`([0-9a-f]{8,64})…?`', rev)))
for t in toks:
    hit = [f for f, h in hs.items() if h.startswith(t)]
    print('hash token %s%s (%d hex digits): %s' % (t[:16], '…' if len(t) > 16 else '', len(t), hit if hit else 'NOT the hash of any of the %d files I hashed' % len(files)))
print('RESULT rev2_c done')

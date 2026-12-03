# tb2b.py : Remarks N, S, the factor and the constant (both statements), Remark R5, Remark 23, by referee tb's program
import tbrules as R
import tbrun as V
import tb2
T, res = tb2.build(18); X0 = tb2.Xs(res)
print('== Remark N: each raised alone in (I) ==')
for r, lo in ((16, 292), (18, 1096), (20, 2376), (22, 11448), (24, 45768)):
    base = T.NP[r]
    a = tb2.Xs(tb2.build(18, np_over={r: base + 2})[1])
    b = tb2.Xs(tb2.build(18, np_over={r: lo})[1])
    c = tb2.Xs(tb2.build(18, np_over={r: lo + 2})[1])
    print('NP(%d) = %d: +2 changes an X: %s | at %d all close: %s | at %d: lost %s' % (r, base, a != X0, lo, all(tb2.closes(b)), lo + 2, tb2.lost(c)))
for r, lo in ((15, 2488), (17, 9878), (19, 34812), (21, 110432), (23, 427406)):
    b = tb2.Xs(tb2.build(18, nu_over={r: lo})[1])
    c = tb2.Xs(tb2.build(18, nu_over={r: lo + 2})[1])
    print('NU(%d) = %d: at %d X unchanged: %s | at %d X unchanged: %s' % (r, T.NUo[r], lo, b == X0, lo + 2, c == X0))
U = {r: R.U(r)[0] for r in range(5, 25, 2)}
print('U(5..23):', U)
Tu, ru = tb2.build(18, nu_over=U)
print('with U(r) for odd r 5..23 in the place of NU(r): X unchanged:', tb2.Xs(ru) == X0, '| b(18..24):', [Tu.b[r] for r in range(18, 25)])
J = {r: R.jnp(r) for r in (16, 18, 20, 22, 24)}
print('J formula at 16..24:', J)
x = tb2.Xs(tb2.build(18, np_over={r: J[r] for r in (18, 20, 22, 24)})[1])
print('J for NP(18..24): shares', tb2.shares(x), 'lost', tb2.lost(x))
for r in (18, 20, 22, 24, 16):
    x = tb2.Xs(tb2.build(18, np_over={r: J[r]})[1])
    print('   J for NP(%d) alone (%d for %d): lost %s shares %s' % (r, J[r], T.NP[r], tb2.lost(x), tb2.shares(x)))
x = tb2.Xs(tb2.build(18, np_over=J)[1])
print('J for NP(16..24), all five: lost', tb2.lost(x))
print('== Remark S: other starts ==')
for first in (16, 14, 12, 10, 8):
    Tn, rn = tb2.build(first)
    x = tb2.Xs(rn)
    print('from', first, ': shares', tb2.shares(x), 'lost', tb2.lost(x), '| b(16), b(17):', Tn.b[16], Tn.b[17])
print('== factor and constant ==')
for lam in (1045074, 1045075):
    x = tb2.Xs(tb2.build(18, lam=lam)[1]); print('(I) factor', lam, 'lost', tb2.lost(x))
for c in (4844442380, 4844442381):
    x = tb2.Xs(tb2.build(18, cconst=c)[1]); print('(I) constant c*10^12 =', c, 'lost', tb2.lost(x))
for lam in (1111919, 1111920):
    Tn, rn = tb2.build(None, lam=lam); x = tb2.Xs(rn); print('(II) factor', lam, 'lost', tb2.lost(x), 'NP(26) =', Tn.NP[26])
from math import isqrt
for c in (5154200000, 5154300000, 5154294311, 5154294312):
    Tn, rn = tb2.build(None, cconst=c); x = tb2.Xs(rn)
    lim36 = isqrt((4 ** 36 - 1) // 36)
    print('(II) constant c*10^12 =', c, 'lost', tb2.lost(x), 'NP(26) =', Tn.NP[26], 'X(36) - largest X:', x[5] - lim36)
print('== Remark R5: rows (a, c, 1) of odd sizes ==')
def r5rows(Tn, sizes):
    cnt = {'odd': [0, 0, 0], 'even': [0, 0, 0]}   # [rows, equal, R5 smaller]
    for m in sizes:
        for sp in R.splits(m):
            if len(sp) == 3 and sp[2] == 1:
                a, c, _ = sp
                r5 = Tn.P(m) + R.r5(Tn, a, c)
                if a % 2:
                    E = R.Ecount(a, c, 1, lambda s: True); S, _ = R.sprime(Tn, a, c, 1)
                    other = Tn.P(m) + E + S; k = 'odd'
                else:
                    other = Tn.P(m) + min(R.r6(Tn, 1, a, c), R.r6pp(Tn, 1, a, c)); k = 'even'
                cnt[k][0] += 1; cnt[k][1] += (other == r5); cnt[k][2] += (r5 < other)
    return cnt
T2, res2 = tb2.build(None)
print('(II), sizes 25..37: [rows, equal, (R5) smaller]:', r5rows(T2, range(25, 39, 2)))
print('(I), sizes 19..37:', r5rows(T, range(19, 39, 2)))
print('== Remark 23: rows of (II), sizes 25..38, that take b(23) / os(21) ==')
b23 = {}; os21 = []; big23 = []
for m in range(25, 39):
    rows = res2[m]['rows']
    bm = max(n for _, n, _, _ in rows)
    om = max(o for _, _, o, _ in rows) if m % 2 else None
    for sp, n, o, p in rows:
        T2.took = set(); T2.cur = None
        if m % 2: R.odd_row(T2, sp, m, {})
        else: R.even_row(T2, sp, m, {})
        if ('b', 23) in T2.took:
            b23[m] = b23.get(m, 0) + 1
            if n == bm or (om is not None and o == om): big23.append((m, sp))
        if ('os', 21) in T2.took: os21.append((m, sp))
print('b(23): by size', b23, 'sum', sum(b23.values()), '| among them a largest row or largest os row:', big23)
print('os(21): rows', len(os21), 'first:', os21[:3])
T9, res9 = tb2.build(None, b_over={23: 953916})
print('(II) with b(23) = 953916: X same:', tb2.Xs(res9) == tb2.Xs(res2), '| (b, os) of 25..37 same:', all((T9.b[r], T9.os[r]) == (T2.b[r], T2.os[r]) for r in range(25, 39, 2)))
print('Remark O: NU(23) + 8*57898 =', T2.NUo[23] + 8 * 57898, '; + 8*59092 =', T2.NUo[23] + 8 * 59092, '; NU(23) + 2*215998 =', T2.NUo[23] + 2 * 215998)

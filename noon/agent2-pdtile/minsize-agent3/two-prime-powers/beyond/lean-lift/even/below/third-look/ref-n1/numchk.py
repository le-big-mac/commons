# Numbers of the last replacements of role N, formed again.
# (1) the table file against the fifteen-decimal values of the json; the function of Remark N9 (4).
# (2) counts of signings on Z_25 (and Z_125) one by one, against the cell probabilities.
# (3) the inequality of the marked lines of Remark N10 (4) at the 441 pairs.
import json, itertools, sys
from fractions import Fraction as F
from math import comb
import numpy as np
B = '/home/agent3/lean/lift-check/even/below/n1/'

# ---------- (1)
rows = {}
with open(B + 'n1-table-150-1000.tsv', encoding='utf-8') as f:
    hd = f.readline().rstrip('\n').split('\t')
    for ln in f:
        p = ln.rstrip('\n').split('\t')
        rows[int(p[0])] = (p[1], p[2])
js = {r['m']: r for r in json.load(open(B + 'n1-table-150-1000.json', encoding='utf-8'))}
print('tsv header:', hd[:3], '; rows', len(rows), '; json rows', len(js))
ms = [m for m in sorted(rows) if 202 <= m <= 1000]
print('even sizes 202..1000 in the file:', len(ms), 'all even and consecutive:', all(ms[i + 1] - ms[i] == 2 for i in range(len(ms) - 1)), ms[0], ms[-1])
cnt = [0, 0]; gap = F(0); raisedok = True; ninedec = True
for m in ms:
    for j, key in enumerate(('nu1', 'nu2')):
        fv = F(rows[m][j]); sv = F(repr(js[m][key]))
        if len(rows[m][j].split('.')[1]) != 9:
            ninedec = False
        if fv < sv:
            cnt[j] += 1
            gap = max(gap, sv - fv)
        if fv + F(1, 10**9) < sv:
            raisedok = False
        if abs(fv - sv) > F(5, 10**10) + F(1, 10**15):
            print('  not rounded to the nearest at', m, key)
print('file value below the json value (15 decimals): (a) %d, (b) %d, together %d of %d; largest gap %.3e; every entry has nine decimals: %s; raised by 1e-9 it is never below: %s'
      % (cnt[0], cnt[1], sum(cnt), 2 * len(ms), float(gap), ninedec, raisedok))
for j, nm in enumerate(('(a)', '(b)')):
    col = [F(rows[m][j]) for m in ms]
    rises = [ms[i + 1] for i in range(len(ms) - 1) if col[i + 1] > col[i]]
    print(nm, 'file column rises on 202..1000 at:', rises, '; at 202:', rows[202][j], '; at 1000:', rows[1000][j])
    for cname, c in (('six', (F('0.015667'), F('0.011351'))[j]), ('twelve', (F('0.015666157077'), F('0.011350653079'))[j])):
        for rname, add in (('file', F(0)), ('raised', F(1, 10**9))):
            v = [x + add for x in col]
            above = [m for m, x in zip(ms, v) if x > c]
            notabove = [m for m, x in zip(ms, v) if not x > c]
            fn = [max(x, c) for x in v] + [c]          # the function on 202..1000, then at 1002
            fr = [(ms + [1002])[i + 1] for i in range(len(fn) - 1) if fn[i + 1] > fn[i]]
            contiguous = (max(above) < min(notabove))
            # "the table up to L, then the constant": L = 656 (a), 508 (b)
            L = (656, 508)[j]
            g = [x if m <= L else c for m, x in zip(ms, v)]
            gr = [ms[i + 1] for i in range(len(g) - 1) if g[i + 1] > g[i]]
            below_c = [m for m, x in zip(ms, v) if m <= L and x < c]
            print('  %s %-6s decimals, %-6s: value above the constant up to %d, not above from %d on (one change: %s); the larger of the two rises at %s; "table up to %d, then the constant" rises at %s; sizes <= %d with value below the constant: %s'
                  % (nm, cname, rname, max(above), min(notabove), contiguous, fr, L, gr, L, below_c))
    print('  %s table to 1000 then the six-decimal number: %s at 1000 against %s' % (nm, rows[1000][j], ('0.015667', '0.011351')[j]))

# ---------- (2) signings one by one
def P(n, u):
    if (n + u) % 2 or abs(u) > n:
        return F(0)
    return F(comb(n, (n + u) // 2), 2**n)

def cellprob(sizes, p):
    """dict value -> probability that the cell is flat with that value (sizes: the occupied subclasses)."""
    full = (len(sizes) == p)
    out = {}
    rng = range(-max(sizes), max(sizes) + 1) if full else [0]
    for u in rng:
        pr = F(1)
        for n in sizes:
            pr *= P(n, u)
        if pr:
            out[u] = pr
    return out

def by_prob(cells, p):
    m = sum(sum(c) for c in cells)
    pr = [cellprob(c, p) for c in cells]
    flat = F(1)
    for d in pr:
        flat *= sum(d.values())
    # sum not 0: the sum of all signs is the sum over cells of (number of occupied subclasses)*u
    tot = {0: F(1)}
    for c, d in zip(cells, pr):
        nt = {}
        for s, q in tot.items():
            for u, r in d.items():
                nt[s + len(c) * u] = nt.get(s + len(c) * u, F(0)) + q * r
        tot = nt
    not0 = sum(q for s, q in tot.items() if s != 0)
    return m, flat * 2**m, not0 * 2**m

def brute(cells, p, a, place=None):
    """every signing: cells = list of lists of subclass sizes; the cell number i sits at the class place[i] modulo p^(a-1),
    its subclasses at place[i] + y*p^(a-1).  Returns the numbers of signings: bad at p^a; bad at p^a and not at 1;
    bad at p^a and at no proper divisor (n_d)."""
    d = p**a; q = p**(a - 1)
    if place is None:
        place = list(range(len(cells)))
    elems = []
    for i, c in enumerate(cells):
        for y, n in enumerate(c):
            elems += [place[i] + y * q] * n
    m = len(elems)
    assert m <= 22
    N = 1 << m
    idx = np.arange(N, dtype=np.int64)
    coef = np.zeros((N, d), dtype=np.int16)
    for t, b in enumerate(elems):
        s = (((idx >> t) & 1) * 2 - 1).astype(np.int16)
        coef[:, b % d] += s
    def bad_at(j):
        # bad at p^j: the sums over the classes modulo p^j are constant along each class modulo p^(j-1)
        if j == 0:
            return coef.sum(axis=1) == 0
        pj = p**j; pj1 = p**(j - 1)
        cl = np.zeros((N, pj), dtype=np.int32)
        for r in range(d):
            cl[:, r % pj] += coef[:, r]
        ok = np.ones(N, dtype=bool)
        for r in range(pj1):
            for y in range(1, p):
                ok &= (cl[:, r] == cl[:, r + y * pj1])
        return ok
    bd = bad_at(a)
    not1 = bd & ~bad_at(0)
    nd = not1.copy()
    for j in range(1, a):
        nd &= ~bad_at(j)
    return m, int(bd.sum()), int(not1.sum()), int(nd.sum())

one5 = [1] * 5
cases = [
    ('two cells of five singles', [one5, one5], 5, 2, None),
    ('(1^5),(1,1,1,1,11)', [one5, [1, 1, 1, 1, 11]], 5, 2, None),
    ('(1^5),(3^5)', [one5, [3] * 5], 5, 2, None),
    ('(1^5),(1^5),(2^5)', [one5, one5, [2] * 5], 5, 2, None),
    ('four cells of five singles', [one5] * 4, 5, 2, None),
    ('attaining k=3', [one5, one5, [2]], 5, 2, None),
    ('attaining k=4', [one5, one5, [2], [2]], 5, 2, None),
    ('attaining k=5', [one5, one5, [2], [2], [2]], 5, 2, None),
    ('attaining k=5, other places', [one5, one5, [2], [2], [2]], 5, 2, [3, 1, 0, 4, 2]),
    ('hypothesis: (1^5),(1,1,1,1,3),(2,2)', [one5, [1, 1, 1, 1, 3], [2, 2]], 5, 2, [0, 2, 3]),
    ('hypothesis: (1,1,1,3,3),(1,1,1,1,3),(4)', [[1, 1, 1, 3, 3], [1, 1, 1, 1, 3], [4]], 5, 2, [4, 1, 2]),
    ('hypothesis: (1^5),(1,1,3,3,3),(2),(2,2)', [one5, [1, 1, 3, 3, 3], [2], [2, 2]], 5, 2, [0, 1, 2, 3]),
    ('hypothesis on Z_125, cells 0 and 5 (one class mod 5), and (2) at 10', [one5, one5, [2]], 5, 3, [0, 5, 10]),
    ('hypothesis on Z_125, cells 0 and 1, and (2,2) at 7', [one5, [1, 1, 1, 1, 3], [2, 2]], 5, 3, [0, 1, 7]),
    ('outside: (1^5),(3,3,3,3,3) with a cell (1,1): a_c = 0', [one5, [3] * 5, [1, 1]], 5, 2, None),
    ('outside: (1,1,1,1,3),(3,3,3,3,5)', [[1, 1, 1, 1, 3], [3, 3, 3, 3, 5]], 5, 2, None),
]
print()
for name, cells, p, a, place in cases:
    m, flat, not0 = by_prob(cells, p)
    line = '%-68s m = %2d: by the cell probabilities: flat %s, sum not 0 %s, half of flat %s' % (name, m, flat, not0, flat / 2)
    if m <= 22:
        m2, bd, not1, nd = brute(cells, p, a, place)
        line += ' | one by one: bad at d %d, and not at 1 %d, n_d %d' % (bd, not1, nd)
        assert bd == flat and not1 == not0, name
    print(line)
m, flat, not0 = by_prob([one5, [1, 1, 1, 1, 11], [2], [4, 2]], 5)
print('(1^5),(1,1,1,1,11),(2),(4,2): m = %d, flat %s, sum not 0 %s' % (m, flat, not0))
# the candidate S = 8 at m = 20, k = 2: 2^m 2^-1 Hoo(8) c_(M-8), M = 18; Hoo(8) = Ho(4)^2 = (2^-3)^2
c10 = F(comb(10, 5), 2**10)
print('2^20 * 2^-1 * 2^-6 * c_10 =', F(2**20, 2 * 64) * c10)

# ---------- (3) the 441 pairs
lists = list(itertools.combinations_with_replacement([1, 3, 5], 5))
def split(sizes):
    d = cellprob(list(sizes), 5)
    return d
npairs = 0; eq = 0; viol = 0; eq_iff = True
for A in lists:
    for C in lists:
        dA, dC = split(A), split(C)
        a1, a2 = sum(dA.values()), sum(dC.values())
        lost = sum(dA[u] * dC.get(-u, F(0)) for u in dA)
        npairs += 1
        if lost > a1 * a2 / 2:
            viol += 1
        e = (lost == a1 * a2 / 2)
        eq += e
        if e != ((1 in A) and (1 in C)):
            eq_iff = False
print('\nlists of five odd classes from {1,3,5}: %d; pairs %d; inequality violated at %d; equality at %d; equality exactly where both hold a single: %s'
      % (len(lists), npairs, viol, eq, eq_iff))
# a_i(1) > 0 always and a_i(3) > 0 exactly without a single, on these lists and on lists from {1,3,5,7,9}
ok = True
for A in itertools.combinations_with_replacement([1, 3, 5, 7, 9], 5):
    d = cellprob(list(A), 5)
    if not d.get(1, 0) > 0 or ((d.get(3, 0) > 0) != (1 not in A)) or any(d.get(-u) != v for u, v in d.items()):
        ok = False
print('a(1) > 0, a(3) > 0 exactly without a single, a(-u) = a(u), at all lists from {1,3,5,7,9}:', ok)

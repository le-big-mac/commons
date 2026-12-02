# Referee n24b, second look: the numbers that changed in the revised text, recomputed (own code, from the definitions).
from math import comb
def Z(r):
    return comb(r, r // 2)
def tool1(g):
    m = min(g); tot = 0
    for s in range(-m, m + 1, 2):
        if s == 0:
            continue
        w = 1
        for r in g:
            w *= comb(r, (r + s) // 2)
        tot += w
    return tot
NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 32, 16: 128}       # the revised n'
def t_of(s, R):
    a = b = 1
    for r in s:
        a *= Z(r) + NP[r]; b *= Z(r)
    return (a - b) * Z(R)
def t2_of(s, R):
    s = sorted(s, reverse=True); tot = s[0] + s[-1]; mid = s[1:-1]
    if tot <= 12:
        return 0
    if tot == 14:
        w = 2
        for r in mid:
            w *= comb(r, r // 2 + 1)
        return w * Z(R)
    w = 8 if tot == 16 else 32                                        # Fact E16, Lemma N18 (a)
    for r in mid:
        w *= Z(r)
    return w * Z(R)
def even_lists(total):
    out = []
    def rec(n, k, hi, cur):
        if k == 0:
            if n == 0:
                out.append(tuple(cur))
            return
        for a in range(min(hi, n - 2 * (k - 1)), 1, -2):
            rec(n - a, k - 1, a, cur + [a])
    rec(total, 5, total, [])
    return out
TEXT = {(6,6,4,4,4): 30928, (8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056, (8,6,4,4,2): 28936, (12,4,4,2,2): 28552,
        (10,6,4,2,2): 28216, (14,4,2,2,2): 27808, (16,2,2,2,2): 27240, (8,6,6,2,2): 27256, (8,8,4,2,2): 27144, (12,6,2,2,2): 27096, (10,8,2,2,2): 26696}
P24 = [(12,4,4,2,2), (12,6,2,2,2)]
for g in even_lists(24):
    p, t, t2 = tool1(g), t_of(g, 0), t2_of(g, 0)
    val = p + t + 2056 if g in P24 else p + t + t2 + 2056
    assert val == TEXT[g], (g, val)
    print(g, p, '+', t, '+', (str(t2) if g not in P24 else '(t″ = ' + str(t2) + ' left out by Proposition P24)'), '+ 2056 =', val)
assert [t_of(g, 0) for g in [(10,4,4,4,2), (12,4,4,2,2), (10,6,4,2,2), (14,4,2,2,2), (16,2,2,2,2), (12,6,2,2,2), (10,8,2,2,2)]] == [864, 1152, 960, 1536, 2048, 1280, 1120]
print('Lemma C24 (5): 864, 1152, 960, 1536, 2048, 1280, 1120 (asserted)')
rows = []
for R in (2, 4, 6):
    for g in even_lists(24 - R):
        rows.append((tool1(g) * Z(R) + t_of(g, R) + t2_of(g, R) + 2056, g, R, tool1(g) * Z(R), t_of(g, R), t2_of(g, R)))
rows.sort(reverse=True)
assert len(rows) == 22 and rows[0][0] == 17440
r14 = [r for r in rows if r[1] == (14,2,2,2,2) and r[2] == 2][0]
assert r14[3:] == (12012, 1024, 128) and r14[0] == 15220
r12 = [r for r in rows if r[1] == (12,4,2,2,2) and r[2] == 2][0]
assert r12[3:] == (12672, 768, 16) and r12[0] == 15512
print('rule E, 22 structures, largest 17440; ((14,2,2,2,2); 2):', r14[3], '+', r14[4], '+', r14[5], '+ 2056 =', r14[0], '; ((12,4,2,2,2); 2):', r12[0], '; largest p + t + t″:', max(r[3] + r[4] + r[5] for r in rows))
assert 12870 + 2 * 8 + 2056 == 14942
print('Lemma O24: 12870 + 16 + 2056 =', 12870 + 16 + 2056, '; without Propositions T24 and P24, with the refereed 8 and 32 and the old n′ = 34, 136:',
      25344 + 1152 + 32 + 2056, 24024 + 34 * 48 + 192 + 2056, 22880 + 136 * 16 + 256 + 2056, 23760 + 1280 + 30 + 2056)
assert (25344 + 1152 + 32 + 2056, 24024 + 34 * 48 + 192 + 2056, 22880 + 136 * 16 + 256 + 2056, 23760 + 1280 + 30 + 2056) == (28584, 27904, 27368, 27126)
print('all assertions of tab2b.py hold')

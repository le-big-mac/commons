# Copy A's own recomputation of R866's function G and of the bound F, from the definitions in
# R866's proof of Lemma III866 (not from the author's sums.py).
# Classes: C (eight), 1, 2 (six each). (Z, obar, zbar) = (70, 8, 24), (20, 2, 8), (20, 2, 8).
import itertools
Z = {'C': 70, '1': 20, '2': 20}
OB = {'C': 8, '1': 2, '2': 2}
ZB = {'C': 24, '1': 8, '2': 8}
L = 5          # levels 1..L
LEV = range(1, L + 1)
BIG = 10 ** 6  # "above every level" for a class without O

def zeta(t, m, v):
    return Z[t] if v < m else ZB[t]

def F(o, m, classes=('C', '1', '2')):
    # o[t] = dict level -> number; m[t] = first level (BIG if none)
    tot = 0
    for v in LEV:
        p = 1
        q = 1
        for t in classes:
            p *= o[t].get(v, 0) + zeta(t, m[t], v)
            q *= zeta(t, m[t], v)
        tot += p - q
    return tot

def G(a, classes=('C', '1', '2')):
    o = {t: {a[t]: OB[t]} for t in classes}
    return F(o, a, classes)

# 1. G over all weak orders of three levels
vals = {}
for aC, a1, a2 in itertools.product(range(1, 4), repeat=3):
    def sg(x, y):
        return '<' if x < y else ('=' if x == y else '>')
    key = (sg(aC, a1), sg(aC, a2), sg(a1, a2))
    g = G({'C': aC, '1': a1, '2': a2})
    if key in vals:
        assert vals[key] == g, (key, vals[key], g)
    vals[key] = g
print('weak orders:', len(vals))
for key in sorted(vals, key=lambda k: -vals[k]):
    print('  aC%sa1 aC%sa2 a1%sa2 : G = %d' % (key[0], key[1], key[2], vals[key]))
big = [k for k in vals if vals[k] > 4464]
print('orders with G > 4464:', big)
assert all(k[0] == '<' and k[1] == '<' and k[2] != '=' for k in big)
assert sorted(set(vals.values()), reverse=True)[:2] == [4544, 4464]

# 2. two-class functions
g2 = {}
for aC, a1 in itertools.product(range(1, 3), repeat=2):
    g2[(aC > a1) - (aC < a1)] = G({'C': aC, '1': a1}, classes=('C', '1'))
print('eight and six: aC<a1 %d, aC=a1 %d, aC>a1 %d; max %d; times 20 = %d' % (g2[-1], g2[0], g2[1], max(g2.values()), 20 * max(g2.values())))
g3 = {}
for a1, a2 in itertools.product(range(1, 3), repeat=2):
    g3[(a1 > a2) - (a1 < a2)] = G({'1': a1, '2': a2}, classes=('1', '2'))
print('six and six: a1<a2 %d, a1=a2 %d; max %d; times 70 = %d' % (g3[-1], g3[0], max(g3.values()), 70 * max(g3.values())))

# 3. brute force over all TRUE distributions on levels 1..L:
#    class of eight: any o_C(v) >= 0 with sum <= 8 (m_C = least level of the support; none allowed);
#    a class of six: none, or 1 or 2 signings on ONE level (Lemma L6).
def dists8():
    yield {}, BIG
    for comp in itertools.product(range(0, 9), repeat=L):
        s = sum(comp)
        if 1 <= s <= 8:
            o = {v: c for v, c in zip(LEV, comp) if c}
            yield o, min(o)
def dists6():
    yield {}, BIG
    for b in LEV:
        for k in (1, 2):
            yield {b: k}, b
n = 0
mx = 0
mx_bad = 0          # largest F among configurations that do NOT have the conclusion of Lemma III+
mx_out2 = 0         # largest bound for the triples whose signing of class 2 is outside O
mx_two = 0
cnt_big = 0
for oC, mC in dists8():
    for o1, m1 in dists6():
        # two-class bound (C and 1)
        f2 = F({'C': oC, '1': o1}, {'C': mC, '1': m1}, classes=('C', '1'))
        mx_two = max(mx_two, f2)
        for o2, m2 in dists6():
            n += 1
            o = {'C': oC, '1': o1, '2': o2}
            m = {'C': mC, '1': m1, '2': m2}
            f = F(o, m)
            mx = max(mx, f)
            concl = (mC < BIG and m1 < BIG and m2 < BIG and m1 != m2 and mC < min(m1, m2))
            if not concl:
                mx_bad = max(mx_bad, f)
            if f > 4464:
                cnt_big += 1
                assert concl
            # triples with the part on class 2 outside O(K_2): sum over v of zeta_2(v) * [two-class bracket]
            out2 = 0
            for v in LEV:
                p = (oC.get(v, 0) + zeta('C', mC, v)) * (o1.get(v, 0) + zeta('1', m1, v))
                q = zeta('C', mC, v) * zeta('1', m1, v)
                out2 += zeta('2', m2, v) * (p - q)
            mx_out2 = max(mx_out2, out2)
print('configurations:', n, 'levels 1..%d' % L)
print('largest F:', mx, '; largest F without the conclusion of III+:', mx_bad, '; configurations with F > 4464:', cnt_big)
print('largest two-class value (eight and six):', mx_two, '; largest bound for the triples with class 2 outside O:', mx_out2)
assert mx == 4544 and mx_bad <= 4464 and mx_two == 208 and mx_out2 <= 4160
print('RESULT: all assertions held')

"""Referee r20ha: the numbers of Statements 3 and 4 of R20h, from the definitions of the text (not from the author's code).
C(r; w), p(s), Q(s, a), rho(s); and a comparison with the table of Statement 4 as it stands in result.as-returned.md.
usage: refnum.py [check]"""
import sys, re
from math import comb

def Cw(r, w):
    """number of signings of r elements with sum w"""
    if r < 0 or abs(w) > r or (r + w) % 2: return 0
    return comb(r, (r + w) // 2)

def parts(total, k, lo=2):
    """lists of k even sizes >= 2, non-increasing, with the given sum"""
    out = []
    def rec(rem, kk, mx, cur):
        if kk == 0:
            if rem == 0: out.append(tuple(cur))
            return
        for x in range(min(mx, rem - lo * (kk - 1)), lo - 1, -2):
            if x * kk < rem: break
            rec(rem - x, kk - 1, x, cur + [x])
    rec(total, k, total, [])
    return out

HEAVY24 = parts(24, 5)
HEAVY22 = parts(22, 5)
SIX22 = [s for s in HEAVY22 if max(s) < 10]
FOUR22 = [s for s in HEAVY22 if max(s) >= 10]

def p(s):
    """signings with five equal sums other than 0"""
    tot = 0
    for w in range(-max(s), max(s) + 1):
        if w == 0: continue
        t = 1
        for x in s: t *= Cw(x, w)
        tot += t
    return tot

def Q(s, a):
    """sum over w != 0, tau = +-2 of prod_{t != a} C(s_t; w) * C(s_a - 4; w + tau); a is an index into s"""
    tot = 0
    for w in range(-30, 31):
        if w == 0: continue
        for tau in (2, -2):
            t = Cw(s[a] - 4, w + tau)
            for k, x in enumerate(s):
                if k != a: t *= Cw(x, w)
            tot += t
    return tot

def less(s, a, k=2):
    l = list(s); l[a] -= k
    return tuple(sorted(l, reverse=True))

# U22's Statement 4, typed by the referee from round24b/u22/result.final.md (lines of (1), (2), (3))
U22 = {(6, 4, 4, 4, 4): 8206, (6, 6, 4, 4, 2): 7714, (8, 4, 4, 4, 2): 7682, (6, 6, 6, 2, 2): 7264, (8, 6, 4, 2, 2): 7234,
       (8, 8, 2, 2, 2): 6786, (10, 4, 4, 2, 2): 7522, (10, 6, 2, 2, 2): 7134, (12, 4, 2, 2, 2): 7242, (14, 2, 2, 2, 2): 7128}
# N22's Lemma C22 (5), typed by the referee from round23/n22/result.final.md
P22 = {(6, 4, 4, 4, 4): 7692, (6, 6, 4, 4, 2): 7200, (8, 4, 4, 4, 2): 7168, (6, 6, 6, 2, 2): 6750, (8, 6, 4, 2, 2): 6720,
       (10, 4, 4, 2, 2): 6720, (12, 4, 2, 2, 2): 6336, (10, 6, 2, 2, 2): 6300, (8, 8, 2, 2, 2): 6272, (14, 2, 2, 2, 2): 6006}

def rho(s22):
    return U22[s22] - p(s22)

if __name__ == '__main__':
    assert len(HEAVY24) == 13 and len(HEAVY22) == 10 and len(SIX22) == 6, (len(HEAVY24), len(HEAVY22))
    print('heavy lists of 24:', HEAVY24)
    print('heavy lists of 22:', HEAVY22)
    for s in HEAVY22:
        print('p%s = %d (N22 has %d) %s; U22 %d; rho %d' % (s, p(s), P22[s], 'EQUAL' if p(s) == P22[s] else 'DIFFERS', U22[s], rho(s)))
        assert p(s) == P22[s]
    rows = []
    for s in HEAVY24:
        for sa in sorted(set(s), reverse=True):
            if sa < 4: continue
            a = s.index(sa); la = less(s, a)
            q = Q(s, a)
            bound = U22[la] if sa == 4 else q + rho(la)
            rows.append((s, sa, q, la, p(la), U22[la], rho(la), bound))
            if sa == 4: assert q == p(la), (s, q, p(la))
    print('rows of my table:', len(rows))
    # the table of Statement 4 as it stands in the text
    txt = open('/home/agent3/lean/lift-check/even/round24d/r20h/result.as-returned.md').read().split('\n')
    i0 = [i for i, l in enumerate(txt) if l.startswith('**Statement 4 ')][0]
    trows = []
    for l in txt[i0 + 1:]:
        if l.startswith('**Statement 5'): break
        if l.startswith('| ('):
            c = [x.strip() for x in l.strip().strip('|').split('|')]
            s = tuple(int(x) for x in re.findall(r'\d+', c[0])); sa = int(c[1]); q = int(c[2])
            la = tuple(int(x) for x in re.findall(r'\d+', c[3])); pp = int(c[4]); u = int(c[5]); rh = int(c[6])
            b = int(re.findall(r'\d+', c[7])[0])
            trows.append((s, sa, q, la, pp, u, rh, b))
    print('rows of the text\'s table:', len(trows))
    diff = 0
    for r in rows:
        if r not in trows: print('MINE NOT IN TEXT:', r); diff += 1
    for r in trows:
        if r not in rows: print('TEXT NOT IN MINE:', r); diff += 1
    print('differences between my table and the text\'s Statement 4:', diff)
    for r in rows: print(r)
    # rho as the text words it
    assert [rho(s) for s in SIX22] == [514] * 6
    print('rho for the four lists:', [(s, rho(s)) for s in FOUR22])
    print('rho((14,2,2,2,2)) with 7688 for 7128:', 7688 - p((14, 2, 2, 2, 2)))

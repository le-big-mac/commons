"""Referee's own recomputation of the 26 rows of Lemma S, from the formulas of its proof.
The constants are entered as the SHARES that stand in the sources and turned into numbers of signings here."""
from fractions import Fraction as F
from math import comb
# beta(r) as they stand: third text (table of part 0 and 'Exact values'), N1, T12, T13
BETA = {1: F(0), 2: F(1, 2), 3: F(1, 4), 4: F(3, 8), 5: F(1, 4), 6: F(11, 32), 7: F(7, 32), 8: F(39, 128),
        9: F(3, 16), 10: F(73, 256), 11: F(43, 256), 12: F(539, 2048), 13: F(315, 2048)}
b = {}
for r, v in BETA.items():
    x = v * 2 ** r; assert x.denominator == 1; b[r] = int(x)
# nu(r): bound for |N| of r elements.  odd r from the quoted items; even r = C(r, r/2) + nu'(r)
nup = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8}       # (8.2) opposite signs; (8.4) sum 0; (8.6); (8.8); Lemma N; Lemma N12
nu = {1: 0, 3: 0, 5: 2}                               # one element; (8.3); (8.5) five equal signs
x = F(1, 16) * 2 ** 7; assert x.denominator == 1; nu[7] = int(x)        # (8.7): share 1/16
x = F(13, 256) * 2 ** 9; assert x.denominator == 1; nu[9] = int(x)      # (8.9): share 13/256
nu[11] = 92                                           # T12 (8.11): 92 of 2048
nu[13] = 252 + 70 + 6 + 2                             # T13 Lemma B: (B5), (B7), (B11), (B13); its last line says 330
for r, v in nup.items(): nu[r] = comb(r, r // 2) + v
N15 = 1204
def parts3(m):
    out = [(m,)]
    out += [(a, m - a) for a in range(m - 1, 0, -1) if a >= m - a]
    out += [(a, c, m - a - c) for a in range(m, 0, -1) for c in range(a, 0, -1) if 0 < m - a - c <= c]
    return out
def myrow(s):
    if len(s) == 1: return (0, 0, 'no split')
    if len(s) == 2:
        a, c = s
        if c == 1: return (0, 0, 'single + empty')
        return (nu[a] * nu[c], b[a] * b[c], 'two classes')
    a, c, d = s
    if d == 1:
        assert c >= 2
        return (2 * (nu[a + 1] // 2) * (nu[c + 1] // 2), 0, 'one single')
    III = b[a] * b[c] * b[d]
    odd = [t for t in s if t % 2]
    if len(odd) == 3:
        mn = min(s); M = sum(comb(a, (a + t) // 2) * comb(c, (c + t) // 2) * comb(d, (d + t) // 2) for t in range(-mn, mn + 1, 2))
        II = M + nup[a + c] * 2 ** d + nup[a + d] * 2 ** c + nup[c + d] * 2 ** a
        return (II, III, 'three odd')
    assert len(odd) == 1
    o = odd[0]; ev = [t for t in s if t % 2 == 0]; assert len(ev) == 2
    cands = [nu[ev[0] + o] * 2 ** ev[1], nu[ev[1] + o] * 2 ** ev[0]]
    return (min(cands), III, 'one odd; candidates %s; pair of evens would give %d' % (cands, nu[ev[0] + ev[1]] * 2 ** o))
ROWS = {}
for s in parts3(15):
    if s == (13, 1, 1): continue
    II, III, kind = myrow(s); ROWS[s] = (N15, II, III, N15 + II + III, kind)
if __name__ == '__main__':
    import re, sys
    print('nu:', [nu[r] for r in range(1, 14)]); print('b :', [b[r] for r in range(1, 14)])
    print('all nu even:', all(nu[r] % 2 == 0 for r in nu))
    print('number of splits other than (13,1,1):', len(ROWS))
    # the text's table, parsed from result.md
    txt = open('/home/agent3/lean/lift-check/even/fifteen/t15/result.md', encoding='utf-8').read()
    start = txt.index('| 3-split | N | II | III | total |'); seg = txt[start:txt.index('(N, II, III are upper bounds', start)]
    theirs = {}
    for line in seg.split('\n'):
        mm = re.match(r'\| \(([0-9,]+)\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|', line)
        if mm: theirs[tuple(int(t) for t in mm.group(1).split(','))] = tuple(int(mm.group(i)) for i in range(2, 6))
    print('rows parsed from the text:', len(theirs)); diff = 0
    for s, (N, II, III, tot, kind) in ROWS.items():
        same = theirs.get(s) == (N, II, III, tot); diff += (not same)
        print(s, N, II, III, tot, '| text:', theirs.get(s), 'SAME' if same else 'DIFFERENT', '|', kind)
    print('rows that differ:', diff, '; rows of the text not in my list:', [s for s in theirs if s not in ROWS])
    print('largest total:', max((v[3], s) for s, v in ROWS.items()))
    print('with N <= 1202 in place of 1204, largest total:', max((v[3] - 2, s) for s, v in ROWS.items()))
    # the author's tables15.out, too
    out = open('/home/agent3/lean/lift-check/even/fifteen/t15/tables15.out', encoding='utf-8').read(); d2 = 0; n2 = 0
    for line in out.split('\n'):
        mm = re.match(r'\| \(([0-9,]+)\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|', line)
        if mm:
            s = tuple(int(t) for t in mm.group(1).split(',') if t); n2 += 1
            if ROWS[s][:4] != tuple(int(mm.group(i)) for i in range(2, 6)): d2 += 1
    print('rows in tables15.out:', n2, 'different from mine:', d2)

"""The proof of Lemma S read for THIRTEEN elements (a consequence for another size): N <= 330 (T13's Lemma B), II and III
by the same crude products, for every 3-split other than (11,1,1).  Second column of totals: with 'II inside N' for two classes."""
from math import comb
from rows26 import nu, nup, b, parts3
def rowm(s):
    if len(s) == 1: return (0, 0)
    if len(s) == 2:
        a, c = s
        return (0, 0) if c == 1 else (nu[a] * nu[c], b[a] * b[c])
    a, c, d = s
    if d == 1: return (2 * (nu[a + 1] // 2) * (nu[c + 1] // 2), 0)
    III = b[a] * b[c] * b[d]; odd = [t for t in s if t % 2]
    if len(odd) == 3:
        mn = min(s); M = sum(comb(a, (a + t) // 2) * comb(c, (c + t) // 2) * comb(d, (d + t) // 2) for t in range(-mn, mn + 1, 2))
        return (M + nup[a + c] * 2 ** d + nup[a + d] * 2 ** c + nup[c + d] * 2 ** a, III)
    o = odd[0]; ev = [t for t in s if t % 2 == 0]
    return (min(nu[ev[0] + o] * 2 ** ev[1], nu[ev[1] + o] * 2 ** ev[0]), III)
ROWS13 = {}
for s in parts3(13):
    if s == (11, 1, 1): continue
    II, III = rowm(s); ROWS13[s] = (330, II, III, 330 + II + III, 330 + (0 if len(s) == 2 else II) + III)
if __name__ == '__main__':
    for s, v in sorted(ROWS13.items(), key=lambda kv: -kv[1][3]): print(s, 'N', v[0], 'II', v[1], 'III', v[2], 'total', v[3], '| with II inside N for two classes:', v[4])
    print('splits:', len(ROWS13), 'largest total:', max((v[3], s) for s, v in ROWS13.items()), 'largest with the two-class remark:', max((v[4], s) for s, v in ROWS13.items()))

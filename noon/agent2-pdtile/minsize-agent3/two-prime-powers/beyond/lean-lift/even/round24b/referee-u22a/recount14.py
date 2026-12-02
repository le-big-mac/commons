# Referee u22a, second look: the multisets that Statement 7 names (referee u22b's two; my three on Z_385), counted by my counter.
import sys
src = open('fam14_u.py').read()
head = src.split('# ---------- my own templates')[0]
sys.argv = ['fam14_u.py', 'recount', '9', '1']
exec(head)
import re
S = [('u22b, Z_25025', [1078, 3500, 4004, 4851, 4851, 5075, 6650, 7777, 7777, 8225, 8360, 8503, 9800, 14795, 15225, 16800, 17655, 18375, 19950, 20229, 21525, 24090], 25025),
     ('u22b, Z_425425', [5551, 67977, 71435, 95480, 129220, 130403, 168630, 173355, 187005, 192829, 200655, 201025, 238425, 268576, 271502, 274428, 275825, 277354, 313040, 313225, 350625, 388025], 425425)]
for l in open('t14-plain.out'):
    mm = re.match(r'type (.) : A = \[(.*?)\] on Z_(\d+) ', l)
    if mm:
        S.append(('mine, type ' + mm.group(1) + ', Z_385', [int(x) for x in mm.group(2).split(',')], int(mm.group(3))))
for name, A, n in S:
    r = analyse(A, n)
    print(name, ": list (14,2,2,2,2):", r['is14'], "; |N'| = %d, |Exc| = %d" % (r['N'], r['Exc']), '; kinds of Exc:', {str(k): v for k, v in r['kinds'].items()},
          "; signings of Fact T'':", r['T2'], '; with a least divisor of three primes:', r['three'], "; |N'| + |Exc| =", r['N'] + r['Exc'], '; fails:', r['fails'])

# the signs of the signings of Exc on the classes of two modulo 5^i, for u22b's multiset on Z_25025 and one of my own third kind
import numpy as np
def signs_on_pairs(A, n, label):
    divs, mask, sig, rej = U.count_all(A, n, rng)
    hv = U.heavy_list(A, n)
    pairs = [c for c in hv[2] if len(c) == 2]
    idxN = np.nonzero((mask != 0) & (sig != 0))[0]
    cache = {}
    tot = opp_all = 0
    for ix in idxN:
        m = int(mask[ix])
        if m not in cache:
            D = [d for t, d in enumerate(divs) if (m >> t) & 1]
            cache[m] = len(minimal(D)) >= 2
        if cache[m]:
            e = U.signs_of(ix)
            tot += 2
            opp_all += 2 * all(e[c[0]] != e[c[1]] for c in pairs)
    print(label, ': signings of Exc:', tot, '; of them with opposite signs on EVERY class of two modulo 5^i:', opp_all)
signs_on_pairs(S[0][1], S[0][2], 'u22b, Z_25025')
signs_on_pairs([16413, 12123, 17843, 14983, 17028, 11953, 21228, 10378, 8278, 6878, 10903, 15278, 20178, 3803, 4999, 14074, 15360, 7935, 5441, 13416, 1207, 1207], 25025, 'mine (third kind), Z_25025')

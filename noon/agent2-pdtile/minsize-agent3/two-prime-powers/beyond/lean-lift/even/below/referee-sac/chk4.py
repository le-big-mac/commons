# chk4.py -- what (S1) rests on: the numbers without P2's Lemma J / J' (every group at Direct + sum of T_C), from my own terms
import json
from fractions import Fraction as Fr
from math import comb
mine = json.load(open('mynum-10-200.json')); K = mine['K']; rows = mine['rows']; D = 1 << K
a = Fr(34766, 10 ** 7); b = Fr(35, 1000)
def need(m): return min(a * 2 ** m, b * comb(m, m // 2))
fails = []; out = {}
for m in range(26, 202, 2):
    r = rows[str(m)]
    tot = sum(int(g['directE']) + int(g['sumTC']) for g in r['groups']) + int(r['three'])
    U = Fr(tot, D) + Fr(r['tail'])
    x = U * 2 ** (m - 1)
    NPfb = 2 * (x.numerator // x.denominator)
    out[m] = NPfb
    if not Fr(NPfb) < need(m): fails.append(m)
    assert NPfb >= r['NP_E']
print('without Lemma J/J\' (Direct + sum of T_C in every group): NP at 26, 28, 30, 40, 60, 100, 200:', [out[m] for m in (26, 28, 30, 40, 60, 100, 200)])
print('quotient to min(0.0034766*2^m, 0.035*C): ', [(m, round(float(Fr(out[m]) / need(m)), 4)) for m in (26, 28, 30, 32, 34, 36, 38, 40, 50, 60, 66, 80, 100, 150, 200)])
print('even m in 26..200 where that number is NOT below min(...):', fails)
print('largest quotient of it over NP*: %.4f at m=%d' % max((float(Fr(out[m], rows[str(m)]['NP_E'])), m) for m in out))
# the same without Lemma A6 as well
fails2 = []
for m in range(26, 202, 2):
    r = rows[str(m)]
    tot = sum(int(g['directE']) + int(g['sumTC_noA6']) for g in r['groups']) + int(r['three'])
    U = Fr(tot, D) + Fr(r['tail']); x = U * 2 ** (m - 1)
    if not Fr(2 * (x.numerator // x.denominator)) < need(m): fails2.append(m)
print('without Lemma J/J\' and without Lemma A6: even m in 26..200 not below min(...):', fails2)
q = max((Fr(rows[str(m)]['NP_S'], rows[str(m)]['NP_E']), m) for m in range(26, 202, 2))
print('NP* with the sum of maxima for p = 5 too, over NP*: largest %.4f at m=%d; first m where they differ: %d' % (float(q[0]), q[1], min(m for m in range(10, 202, 2) if rows[str(m)]['NP_S'] != rows[str(m)]['NP_E'])))
r = rows['26']
for g in r['groups']:
    if (g['p'], g['j']) in ((5, 1), (5, 2), (7, 1), (11, 1), (13, 1)):
        print('m=26 group (%d,%d): 2^26*Direct = %s at %s ; 2^26*sum T_C = %.1f ; 2^26*sum T_J = %.1f ; 2^26*group = %.1f (%s)' % (
            g['p'], g['j'], Fr(int(g['directE']), D) * 2 ** 26, g['whereE'], float(Fr(int(g['sumTC']), D) * 2 ** 26), float(Fr(int(g['sumTJ']), D) * 2 ** 26), float(Fr(int(g['groupE']), D) * 2 ** 26), g['branchE']))
print('m=26: 2^26*(three primes) = %.1f ; 2^26*U = %.1f' % (float(Fr(int(r['three']), D) * 2 ** 26), float(Fr(r['U_E']) * 2 ** 26)))
# which group is on which branch
for m in (26, 40, 100, 200):
    r = rows[str(m)]
    print('m=%d: groups on the branch "NS fails":' % m, [(g['p'], g['j']) for g in r['groups'] if g['branchE'] != 'NS holds'])

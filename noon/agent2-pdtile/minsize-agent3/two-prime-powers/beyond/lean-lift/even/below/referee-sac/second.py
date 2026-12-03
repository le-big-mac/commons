# second.py -- second look: the new numbers from my own terms (mynum-10-200.json, made at the first look by mynum.py),
# with the tail term from 38; against sa/np-star.tsv (24 columns), the file as returned, and the tables of the revised text.
import json, re
from fractions import Fraction as Fr
from math import comb
mine = json.load(open('mynum-10-200.json')); K = mine['K']; rows = mine['rows']; D = 1 << K
a = Fr(34766, 10 ** 7); b = Fr(35, 1000)
def need(m): return min(a * 2 ** m, b * comb(m, m // 2))
def fl(x): return (x.numerator // x.denominator)
MS = list(range(10, 202, 2)); BIG = [m for m in MS if m >= 26]
U = {}; NP = {}
for m in MS:
    r = rows[str(m)]; g = r['groups']
    three = int(r['three']); tail = Fr(287, 10 ** 7) if m >= 38 else Fr(0)
    def tot(f): return Fr(sum(f(x) for x in g) + three, D) + tail
    U[m] = {
        'star': tot(lambda x: max(int(x['sumTC']), int(x['directE']) + int(x['sumTJ']))),
        'circ': tot(lambda x: int(x['directE']) + int(x['sumTC'])),
        'star_noA6': tot(lambda x: max(int(x['sumTC_noA6']), int(x['directE']) + int(x['sumTJ_noA6']))),
        'circ_noA6': tot(lambda x: int(x['directE']) + int(x['sumTC_noA6'])),
        'star_sumX': tot(lambda x: max(int(x['sumTC']), int(x['directS']) + int(x['sumTJ']))),
    }
    NP[m] = {k: 2 * fl(v * 2 ** (m - 1)) for k, v in U[m].items()}
    U[m]['pp'] = Fr(sum(int(x['directE']) for x in g), D)
    U[m]['tail'] = tail
# ---- Theorem B (a)
assert NP[26]['star'] == 145308 and NP[36]['star'] == 115552024 and NP[40]['star'] == 1747025862
print('ASSERTED: NP*(26) = 145308, NP*(36) = 115552024, NP*(40) = 1747025862 (tail term from 38)')
assert all(NP[m][k] % 2 == 0 for m in MS for k in NP[m]); print('ASSERTED: all five rows even at every even m 10..200')
def where_not(k): return [m for m in BIG if not Fr(NP[m][k]) < need(m)]
res = {k: where_not(k) for k in ('star', 'star_noA6', 'circ', 'circ_noA6', 'star_sumX')}
print('even m in 26..200 NOT below min(0.0034766*2^m, 0.035*C):', res)
assert res['star'] == [] and res['star_noA6'] == [] and res['circ'] == [26] and res['circ_noA6'] == [26, 28, 30, 32] and res['star_sumX'] == []
print('ASSERTED: Theorem B (a), (b), (c): NP* 26..200; without A6 26..200; NP° 28..200, not 26; without both 34..200, not 26, 28, 30, 32')
assert NP[26]['circ'] == 242720 and NP[28]['circ'] == 898444 and NP[40]['circ'] == 2699193166 and NP[60]['circ'] == 2123757091125284
assert NP[100]['circ'] == 1704742723219796543932311748 and NP[200]['circ'] == 1483503516599053602544717355787475248560518894823782630836
print('ASSERTED: NP°(26), (28), (40), (60), (100), (200) as in part 0, point 5')
print('NP° over the smaller: ', [(m, '%.4f' % float(Fr(NP[m]['circ']) / need(m))) for m in (26, 28, 40, 60, 100, 200)], ' largest for m >= 28: %.4f at %d' % max((float(Fr(NP[m]['circ']) / need(m)), m) for m in BIG if m >= 28))
print('NP°(26) over 0.0034766*2^26: %.4f ; over 0.035*C(26,13): %.4f' % (float(Fr(NP[26]['circ']) / (a * 2 ** 26)), float(Fr(NP[26]['circ']) / (b * comb(26, 13)))))
q = [(Fr(NP[m]['circ'], NP[m]['star']), m) for m in BIG]
print('NP°/NP* on 26..200: %.4f at %d to %.4f at %d' % (float(min(q)[0]), min(q)[1], float(max(q)[0]), max(q)[1]))
q = [(Fr(NP[m]['star_sumX'], NP[m]['star']), m) for m in BIG]
print('NP* with the sum of maxima for 5 over NP*: largest %.4f at %d ; equal for m <=' % (float(max(q)[0]), max(q)[1]), max(m for m in MS if all(NP[x]['star_sumX'] == NP[x]['star'] for x in MS if x <= m)), '; at 28, 40:', NP[28]['star_sumX'], NP[40]['star_sumX'])
pp = [(U[m]['pp'] / U[m]['star'], m) for m in BIG]
print('prime power terms, share of U(m), 26..200: %.2f at %d to %.2f at %d ; at 26: %.2f ; Direct(5,1,26) alone: %.2f' % (
    100 * float(min(pp)[0]), min(pp)[1], 100 * float(max(pp)[0]), max(pp)[1], 100 * float(U[26]['pp'] / U[26]['star']),
    100 * float(Fr(int(rows['26']['groups'][0]['directE']), D) / U[26]['star'])))
ppc = [(U[m]['pp'] / U[m]['circ'], m) for m in BIG]
print('  (the same sum as a share of U°(m): %.2f at %d to %.2f at %d)' % (100 * float(min(ppc)[0]), min(ppc)[1], 100 * float(max(ppc)[0]), max(ppc)[1]))
print('largest NP*/need: %.7f at %d' % max((float(Fr(NP[m]['star']) / need(m)), m) for m in BIG))
sc = [(Fr(NP[m]['star'], comb(m, m // 2)), m) for m in BIG]
print('NP*/C: least %.7f at %d, largest %.7f at %d' % (float(min(sc)[0]), min(sc)[1], float(max(sc)[0]), max(sc)[1]))
# ---- the file
lines = open('../sa/np-star.tsv').read().rstrip('\n').split('\n'); hdr = lines[0].split('\t')
tsv = {int(l.split('\t')[0]): l.split('\t') for l in lines[1:]}
old = {int(l.split('\t')[0]): l.split('\t') for l in open('../sa/np-star.as-returned.tsv').read().rstrip('\n').split('\n')[1:]}
print('columns of the file:', len(hdr));
for i, h in enumerate(hdr[17:], 17): print('   col', i, h)
nd = 0; nc = 0
def shares(m):
    r = rows[str(m)]; G = {(g['p'], g['j']): g for g in r['groups']}; u = U[m]['star']
    g5 = Fr(int(G[(5, 1)]['groupE']), D); g25 = Fr(int(G[(5, 2)]['groupE']), D) if (5, 2) in G else Fr(0); g7 = Fr(int(G[(7, 1)]['groupE']), D) if (7, 1) in G else Fr(0)
    oth = sum(Fr(int(g['groupE']), D) for k, g in G.items() if k not in ((5, 1), (5, 2), (7, 1)))
    return G, g5, g25, g7, oth, u
for m in MS:
    t = tsv[m]; G, g5, g25, g7, oth, u = shares(m); g = G[(5, 1)]
    J = 2 * ((46355 * 2 ** (m - 1)) // 10 ** 7); n = NP[m]['star']; C = comb(m, m // 2)
    exp = [str(m), str(n), '%.6f' % (n / 2 ** m), '%.5f' % float(Fr(n, C)), '%.4f' % float(Fr(n, J)), '%.4f' % float(Fr(n) / (a * 2 ** m)), '%.4f' % float(Fr(n) / (b * C)),
           '%.6f' % float(g5), g['branchE'], '%.6f' % float(Fr(int(g['directE']), D)), '%.6f' % float(Fr(int(g['sumTC']), D)), '%.6f' % float(Fr(int(g['sumTJ']), D)),
           '%.6f' % float(g25), '%.6f' % float(g7), '%.7f' % float(oth), '%.7f' % float(Fr(int(rows[str(m)]['three']), D)), '%.7f' % float(U[m]['tail']),
           str(NP[m]['star_noA6']), str(NP[m]['circ']), '%.4f' % float(Fr(NP[m]['circ']) / (a * 2 ** m)), '%.4f' % float(Fr(NP[m]['circ']) / (b * C)),
           str(NP[m]['circ_noA6']), '%.4f' % float(U[m]['pp'] / U[m]['star']), str(NP[m]['star_sumX'])]
    for i, (x, y) in enumerate(zip(t, exp)):
        nc += 1
        if x != y: nd += 1; print('DIFF m=%d col %d (%s): file %s mine %s' % (m, i, hdr[i], x, y))
print('np-star.tsv against my numbers: %d comparisons (%d rows, %d columns), differences: %d' % (nc, len(MS), len(hdr), nd))
dif = [(m, i, old[m][i], tsv[m][i]) for m in MS for i in range(18) if old[m][i] != tsv[m][i]]
print('np-star.tsv against the file as returned, its eighteen columns: differences:', dif)
assert all(d[0] == 36 for d in dif)
# ---- the tables of the revised text
txt = open('../sa/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
nrow = 0; nbad = 0
for ln in txt:
    f = [x.strip() for x in ln.split('|')]
    if len(f) >= 8 and f[1].isdigit() and f[2].isdigit() and int(f[1]) in NP:
        m = int(f[1]); nrow += 1; n = NP[m]['star']; C = comb(m, m // 2)
        J = 2 * ((46355 * 2 ** (m - 1)) // 10 ** 7)
        exp = [str(n), '%.6f' % (n / 2 ** m), '%.5f' % float(Fr(n, C)), '%.4f' % float(Fr(n, J)), '%.4f' % float(Fr(n) / (a * 2 ** m)), '%.4f' % float(Fr(n) / (b * C))]
        got = f[2:8]
        if len(f) >= 12:
            G, g5, g25, g7, oth, u = shares(m); rest = u - g5 - g25 - g7
            exp += ['%.1f%% (h)' % float(100 * g5 / u) if G[(5, 1)]['branchE'] == 'NS holds' else '%.1f%%' % float(100 * g5 / u), '%.1f%%' % float(100 * g25 / u), '%.1f%%' % float(100 * g7 / u), '%.1f%%' % float(100 * rest / u)]
            got = f[2:12]
        if exp != got: nbad += 1; print('TABLE DIFF m=%d' % m, [(x, y) for x, y in zip(got, exp) if x != y], '| row:', ln[:160])
print('table rows of the revised text with m and NP* in the first two columns:', nrow, ' rows with a difference:', nbad)
tm = [m for m in BIG if m <= 80 or m % 10 == 0]
S = []
for m in tm:
    G, g5, g25, g7, oth, u = shares(m); S.append([float(100 * x / u) for x in (g5, g25, g7, u - g5 - g25 - g7)])
print('rows of part 9: ranges of the four shares:', ['%.2f..%.2f' % (min(s[i] for s in S), max(s[i] for s in S)) for i in range(4)])
G, g5, g25, g7, oth, u = shares(36); print('m=36 shares: %.2f %.2f %.2f %.2f' % tuple(float(100 * x / u) for x in (g5, g25, g7, u - g5 - g25 - g7)))
S2 = []
for m in BIG:
    G, g5, g25, g7, oth, u = shares(m); S2.append([float(100 * x / u) for x in (g5, g25, g7, u - g5 - g25 - g7)])
print('every even m 26..200: ranges of the four shares:', ['%.2f..%.2f' % (min(s[i] for s in S2), max(s[i] for s in S2)) for i in range(4)])
print('tail share of U at 38, 40, 200: %.2f %.2f %.2f' % tuple(100 * float(U[m]['tail'] / U[m]['star']) for m in (38, 40, 200)))
# the searcher's counts as the author's first output holds them (held against best.json by my cmp2.py at the first look)
auth = {r['m']: r for r in json.load(open('../sa/sanum-10-200.json'))}
print('NP* over the search counts (counts from the author\'s output of the first look):', [(m, '%.4f' % float(Fr(NP[m]['star'], auth[m]['search']))) for m in MS if auth[m].get('search')])
print('NP*(36) quotients: of 2^m %.6f, of C %.5f, of J %.4f, of S1a %.4f, of S1b %.4f ; without A6 at 36: %d' % (
    NP[36]['star'] / 2 ** 36, float(Fr(NP[36]['star'], comb(36, 18))), float(Fr(NP[36]['star'], 2 * ((46355 * 2 ** 35) // 10 ** 7))), float(Fr(NP[36]['star']) / (a * 2 ** 36)), float(Fr(NP[36]['star']) / (b * comb(36, 18))), NP[36]['star_noA6']))
json.dump({str(m): NP[m] for m in MS}, open('second-np.json', 'w'))

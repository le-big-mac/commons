# Reader, second look: the author's lopsided files and cube files, recounted from the definition.
import json
from fractions import Fraction
d = json.load(open('../second/mine/lopsided-89.json'))
P, Q = d['P'], d['Q']; C = [tuple(c) for c in d['centres']]
big = [(x + P * i, y + Q * j, z) for (x, y, z) in C for i in range(3) for j in range(3)]
least = min(abs(p[0] - q[0]) + abs(p[1] - q[1]) + abs(p[2] - q[2]) for a, p in enumerate(big) for q in big[:a])
n = [sum(1 for c in C if c[2] == z) for z in (1, 2, 3)]
print('lopsided-89.json: block', P, 'by', Q, '; centres', len(C), 'different', len(set(C)), '; layers used', sorted(set(c[2] for c in C)), '; by layer', n,
      '; least distance on 3 x 3 copies', least, '; 3n1+2n2+n3 =', 3 * n[0] + 2 * n[1] + n[2], 'against', Fraction(6 * P * Q, 7), '; file says', d['by_layer'], d['value'], d['status'])
mine = [(0, 0, 1), (3, 0, 2), (7, 0, 3), (1, 1, 3), (2, 1, 1), (5, 1, 3), (6, 1, 1), (3, 2, 3), (4, 2, 1), (7, 2, 2), (0, 3, 1), (2, 3, 2), (5, 3, 2), (0, 4, 3), (3, 4, 1), (4, 4, 3), (6, 4, 1), (1, 5, 1), (2, 5, 3), (7, 5, 2), (3, 6, 2), (5, 6, 1), (6, 6, 3), (0, 7, 3), (2, 7, 1), (4, 7, 3), (7, 7, 1), (1, 8, 2), (4, 8, 1), (6, 8, 2)]
print('   the same set of centres as my 8 by 9 of the first look:', set(C) == set(mine))
rs = [json.loads(l) for l in open('../second/mine/lopsided-tori.jsonl')]
print('lopsided-tori.jsonl: records', len(rs), '; blocks from', min((r['P'], r['Q']) for r in rs), 'to', max((r['P'], r['Q']) for r in rs), '; different blocks', len(set((r['P'], r['Q']) for r in rs)),
      '; weights', sorted(set(tuple(r['w']) for r in rs)), '; proved', sum(r['proved'] for r in rs), '; above 6/7:', [(r['P'], r['Q'], r['found'], r['proved'], r['by_layer']) for r in rs if Fraction(r['found'], r['P'] * r['Q']) > Fraction(6, 7)])
print('   flag above_the_tiling agrees with my recount of it in every record:', all(r['above_the_tiling'] == (Fraction(r['found'], r['P'] * r['Q']) > Fraction(6, 7)) for r in rs))
print('   sum of seconds over the records: %.0f; over the records after 8 by 9: %.0f' % (sum(r['seconds'] for r in rs), sum(r['seconds'] for r in rs[[ (r['P'], r['Q']) for r in rs].index((8, 9)) + 1:])))
# cubes
for fn in ('count3-3-6.json', 'count3-7-8.json'):
    J = json.load(open('../second/mine/' + fn))
    for side, r in sorted(J.items()):
        s = int(side); C = [tuple(c) for c in r['centres']]
        least = min(abs(p[0] - q[0]) + abs(p[1] - q[1]) + abs(p[2] - q[2]) for a, p in enumerate(C) for q in C[:a])
        inside = all(0 <= t < s for c in C for t in c)
        ceil7 = -(-s ** 3 // 7)
        print('cube of side', s, ': found', r['found'], '; centres in file', len(C), 'different', len(set(C)), 'inside', inside, '; least distance', least, '; proved', r['proved'], 'bound', r['bound'],
              '; a seventh rounded up', ceil7, '(file:', r['ceiling_of_a_seventh'], ') ; more by', r['found'] - ceil7, '; seconds', r['seconds'])

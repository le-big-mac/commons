# thirteen-check.py : reads thirteen.json ALONE and checks, for each of the thirteen graphs, that it has three neighbours at every vertex and that
# the stored classes give a perfect code of (graph) x P_3: the vertices of class A in layer 1, of class H in layer 2, of class B in layer 3.
import json
d = json.load(open('/home/agent2/crosses-dims/groups/thirteen.json')); allok = True
for g in d['graphs']:
    nbr = g['neighbours']; col = g['classes']; n = len(nbr)
    cubic = all(len(set(r)) == 3 and i not in r for i, r in enumerate(nbr)) and all(i in nbr[j] for i in range(n) for j in nbr[i])
    code = {(i, {'A': 1, 'H': 2, 'B': 3}[c]) for i, c in enumerate(col) if c != 'O'}
    bad = sum(1 for i in range(n) for z in (1, 2, 3) if sum(1 for x in [(i, z)] + [(j, z) for j in nbr[i]] + [(i, z2) for z2 in (z - 1, z + 1) if 1 <= z2 <= 3] if x in code) != 1)
    allok = allok and cubic and bad == 0 and n == g['vertices']
    print('%-12s %3d vertices, girth %2d, %s, %s: three neighbours each: %s; classes A, B, H, O: %s; vertices of the product without exactly one code vertex near: %d' % (g['name'], n, g['girth'], 'a Cayley graph' if g['cayley'] else 'not a Cayley graph', 'covers the Coxeter graph' if g['covers_coxeter'] else 'does not cover the Coxeter graph', 'yes' if cubic else 'NO', [col.count(c) for c in 'ABHO'], bad))
print('all thirteen pass: %s' % ('yes' if allok and len(d['graphs']) == 13 else 'NO'))

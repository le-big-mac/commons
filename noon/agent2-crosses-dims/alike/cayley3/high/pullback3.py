"""cubic/high/pullback3.py : fillings OF MY OWN for the three graphs that only the recount's search filled (item m of the checker's
second look): each of them covers the Coxeter graph (with-recount/covers-cox-recount-only.by-c.out), and a filling of the
Coxeter graph pulled back along a covering map is a filling.  Here: every filling of the Coxeter graph is found by trying
(the four centres of the middle layer in every way, then the two layers on the six lines that are left), each is checked from the
definition; the covering map of each of the three graphs is found again by the C search (covers-small, as covers-cox-c.py calls
it) and checked from the definition of a covering; the first filling is pulled back and CHECKED FROM THE DEFINITION on the
census's own graph.  The fillings go to ../found-pullback/."""
import itertools, json, os, subprocess, sys
H = '/home/agent2/cayley-census/cubic/'; D = H + 'high/'; O = H + 'found-pullback/'; os.makedirs(O, exist_ok=True)
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
LINES = [(0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2)]
T = [t for t in itertools.combinations(range(7), 3) if t not in {tuple(sorted(l)) for l in LINES}]; assert len(T) == 28
C = [[j for j, u in enumerate(T) if not set(t) & set(u)] for t in T]; assert all(len(x) == 3 for x in C)
# every filling of the Coxeter graph in three layers: B = 4 points with no common neighbours and no two joined; the 12 points
# that are neither in B nor next to it must fall into 6 joined pairs, one end in the first layer and one in the third
fill = []
for B in itertools.combinations(range(28), 4):
    near = [set(C[b]) | {b} for b in B]
    if len(set().union(*near)) != 16: continue
    rest = [v for v in range(28) if not any(v in s for s in near)]; assert len(rest) == 12
    pairs = sorted({tuple(sorted((v, u))) for v in rest for u in C[v] if u in rest})
    if len(pairs) != 6 or len({x for p in pairs for x in p}) != 12: continue
    for bits in itertools.product((0, 1), repeat=6):
        A = [p[b] for p, b in zip(pairs, bits)]; Cc = [p[1 - b] for p, b in zip(pairs, bits)]
        code = [(v, 1) for v in A] + [(v, 2) for v in B] + [(v, 3) for v in Cc]
        if check(C, 3, code): fill.append((sorted(A), sorted(B), sorted(Cc)))
print('the Coxeter graph (28 points): %d fillings in three layers, each checked from the definition (a filling and its mirror, the first and third layers changed over, are counted as two)' % len(fill))
assert fill and all((c, b, a) in fill for a, b, c in fill)
A0, B0, C0 = fill[0]; layer = {**{v: 1 for v in A0}, **{v: 2 for v in B0}, **{v: 3 for v in C0}}
w = open(D + 'with-recount.out', encoding='utf-8').read(); import re
three = sorted((int(a), int(b)) for a, b in re.findall(r'\((\d+), (\d+)\)', re.search(r'of them have a perfect code \[(.*?)\]', w).group(1))); assert len(three) == 3
p = subprocess.Popen([H + 'covers-small', '5000000'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
p.stdin.write('%d\n%s\n' % (len(C), ' '.join(str(u) for x in C for u in x))); p.stdin.flush()
for n, line in three:
    g = json.load(open(D + 'with-recount/graph-%d-%d.json' % (n, line))); X = g['neighbours']; assert len(X) == n and g['line'] == line
    p.stdin.write('%d\n%s\n' % (n, ' '.join(str(u) for x in X for u in x))); p.stdin.flush(); ans = p.stdout.readline().split(); assert ans[0] == 'COVERS', ans[:2]
    img = [int(x) for x in ans[2:]]; assert len(img) == n and all(sorted(img[u] for u in X[v]) == sorted(C[img[v]]) for v in range(n)) and set(img) == set(range(28))
    code = sorted((v, layer[img[v]]) for v in range(n) if img[v] in layer); ok = check(X, 3, code); bad = check(X, 3, code[1:])
    by = [sum(1 for v, z in code if z == k) for k in (1, 2, 3)]
    print('%s line %d (%d points): the Coxeter graph\'s first filling pulled back along my covering map: %d, %d and %d centres in the three layers; %s by my function on the census\'s own graph; with one centre taken away: %s' % (g['file'], line, n, by[0], by[1], by[2], 'A PERFECT PACKING' if ok else 'NOT a packing', 'a packing (THE CHECK IS BROKEN)' if bad else 'not a packing, as it must be'))
    assert ok and not bad
    json.dump({'file': g['file'], 'line': line, 'layers': 3, 'points': n, 'neighbours': X, 'centres': code, 'found by': 'a covering map onto the Coxeter graph (covers-small.c) and a filling of the Coxeter graph pulled back; checked here'}, open(O + '%s.line-%d.h-3.packing.json' % (g['file'][:-3], line), 'w'))
p.stdin.close(); p.wait(); assert p.returncode == 0
print('fillings of my own for %d graphs written to found-pullback/' % len(three))

# make-check.py : the page's second hand, in Python, written apart from core.js: the two boards' cells, what each centre covers, the six
# packings of the first board, and for the second board the most of its 43 cells that can be covered exactly once with none covered twice.
# Writes page-check.json, which the page's test holds against core.js.
import itertools, json, sys
sys.setrecursionlimit(10000)
# board 1: a ring of three slices of the 3-by-3 beam.  Cells (s, i, j), s = 0, 1, 2 (slices, in a ring), i, j = 0, 1, 2.
def ball1(c):
    s, i, j = c; out = [(s, i, j), ((s + 1) % 3, i, j), ((s - 1) % 3, i, j)]
    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        if 0 <= i + di < 3 and 0 <= j + dj < 3: out.append((s, i + di, j + dj))
    return out
cells1 = [(s, i, j) for s in range(3) for i in range(3) for j in range(3)]
sols = []
def go1(k, cov, chosen):
    while k < 27 and cells1[k] in cov: k += 1
    if k == 27: sols.append(sorted(chosen)); return
    for u in ball1(cells1[k]):
        b = ball1(u)
        if any(x in cov for x in b): continue
        go1(k + 1, cov | set(b), chosen + [u])
go1(0, set(), [])
sols = sorted(set(tuple(s) for s in sols)); assert len(sols) == 6 and all(len(s) == 5 for s in sols)
# board 2: three layers, two unbounded directions.  Cells (x, y, z), z = 1, 2, 3.  The 43 cells within 3 steps of (0, 0, 1) are to be covered;
# a centre may stand on any cell within 4 steps (further off it covers none of them).
def nb2(c):
    x, y, z = c; out = [(x + 1, y, z), (x - 1, y, z), (x, y + 1, z), (x, y - 1, z)]
    if z > 1: out.append((x, y, z - 1))
    if z < 3: out.append((x, y, z + 1))
    return out
def within(R): return sorted((x, y, z) for z in (1, 2, 3) for x in range(-R, R + 1) for y in range(-R, R + 1) if abs(x) + abs(y) + (z - 1) <= R)
need = within(3); board = within(4); assert len(need) == 43 and len(board) == 79
needs = set(need); ball2 = {u: [w for w in [u] + nb2(u) if w in needs] for u in board}
order = sorted(need, key=lambda c: (abs(c[0]) + abs(c[1]) + c[2] - 1, c)); best = [0, None]
def go2(k, count, centres, good, lost):
    # good: cells covered once so far; lost: cells given up (left uncovered for ever).  Bound: 43 - lost.
    if 43 - lost <= best[0]: return
    while k < 43 and count[order[k]] == 1: k += 1
    if k == 43:
        if good > best[0]: best[0] = good; best[1] = sorted(centres)
        return
    v = order[k]
    for u in [v] + nb2(u_ := v):
        if u in centres or u not in ball2: continue
        t = ball2[u]
        if any(count[w] for w in t): continue
        for w in t: count[w] = 1
        centres.add(u); go2(k + 1, count, centres, good + len(t), lost); centres.discard(u)
        for w in t: count[w] = 0
    count[v] = 1; go2(k + 1, count, centres, good, lost + 1); count[v] = 0          # give v up: mark it so that no later centre covers it
count = {c: 0 for c in need}; go2(0, count, set(), 0, 0)
# giving a cell up by marking it means no later centre may cover it at all, which is what "left uncovered" means; so best[0] is the true maximum
# what the page must count after some lists of taps (the cells are named as the page names them)
def id1(c): return 'b%d%d%d' % c
def id2(c): return 's%d_%d_%d' % (c[2], c[0], c[1])
def count1(centres):
    cov = {c: 0 for c in cells1}
    for u in centres:
        for w_ in ball1(u): cov[w_] += 1
    return {'once': sum(1 for c in cells1 if cov[c] == 1), 'more': sum(1 for c in cells1 if cov[c] > 1), 'none': sum(1 for c in cells1 if cov[c] == 0), 'twice': sorted(id1(c) for c in cells1 if cov[c] > 1), 'covered': sorted(id1(c) for c in cells1 if cov[c] == 1)}
def count2(centres):
    cov = {c: 0 for c in board}
    for u in centres:
        for w_ in [u] + nb2(u):
            if w_ in cov: cov[w_] += 1
    return {'once': sum(1 for c in need if cov[c] == 1), 'more': sum(1 for c in need if cov[c] > 1), 'none': sum(1 for c in need if cov[c] == 0), 'twice': sorted(id2(c) for c in need if cov[c] > 1), 'covered': sorted(id2(c) for c in need if cov[c] == 1), 'bare': sorted(id2(c) for c in need if cov[c] == 0)}
# the mark that a cell in exactly one cross must carry: the side on which its centre lies in its own slice or layer (n, s, w, e as drawn:
# a row further up is n), or "before"/"after" when its centre is the same cell of the slice before or after (the layer below or above)
def marks1(centres):
    cov = {c: [] for c in cells1}
    for u in centres:
        for w_ in ball1(u): cov[w_].append(u)
    out = {}
    for c in cells1:
        if len(cov[c]) == 1 and c not in centres:
            u = cov[c][0]
            out[id1(c)] = ('n' if u[1] == c[1] - 1 else 's' if u[1] == c[1] + 1 else 'w' if u[2] == c[2] - 1 else 'e') if u[0] == c[0] else ('after' if (u[0] - c[0]) % 3 == 1 else 'before')
    return out
def marks2(centres):
    cov = {c: [] for c in board}
    for u in centres:
        for w_ in [u] + nb2(u):
            if w_ in cov: cov[w_].append(u)
    out = {}
    for c in board:
        if len(cov[c]) == 1 and c not in centres:
            u = cov[c][0]
            out[id2(c)] = ('n' if u[1] == c[1] - 1 else 's' if u[1] == c[1] + 1 else 'w' if u[0] == c[0] - 1 else 'e') if u[2] == c[2] else ('after' if u[2] > c[2] else 'before')
    return out
cases = {'beam': [], 'slab': []}
for taps in ([(0, 1, 1)], [(0, 1, 1), (1, 0, 0), (1, 0, 1)], [(0, 0, 0), (1, 0, 0), (2, 0, 0)], [(2, 2, 1), (0, 2, 1)]):
    cases['beam'].append({'taps': [id1(c) for c in taps], 'count': count1(taps), 'marks': marks1(taps)})
for taps in ([(0, 0, 1)], [(0, 0, 1), (1, 0, 1)], [(4, 0, 1)], [(0, 0, 2), (2, 1, 2)], [(0, 0, 3), (0, 3, 1), (-3, 0, 2)], [(0, 0, 1), (0, 0, 2), (0, 0, 3)]):
    cases['slab'].append({'taps': [id2(c) for c in taps], 'count': count2(taps), 'marks': marks2(taps)})
bestc = count2([tuple(c) for c in best[1]]); assert bestc['once'] == 42 and bestc['more'] == 0 and len(bestc['bare']) == 1
layers = {str(z): {'board': sum(1 for c in board if c[2] == z), 'need': sum(1 for c in need if c[2] == z)} for z in (1, 2, 3)}
# the fold on other networks: the Coxeter graph and its four classes, by a second hand (points as number pairs (x : 1) and (1 : 0) for infinity;
# two pairs of points are harmonic when [a,c][b,d] + [a,d][b,c] = 0 modulo 7, with [p,q] = p0 q1 - p1 q0); neither core.js nor the picture's program has a part in it
PT = [(x, 1) for x in range(7)] + [(1, 0)]; br = lambda p, q: (p[0] * q[1] - p[1] * q[0]) % 7
nm = lambda p: '∞' if p == (1, 0) else str(p[0]); pname = lambda P: '{%s}' % ', '.join(sorted((nm(P[0]), nm(P[1])), key=lambda s: (s == '∞', s)))
prs = list(itertools.combinations(PT, 2)); harm = lambda P, R: len(set(P) | set(R)) == 4 and (br(P[0], R[0]) * br(P[1], R[1]) + br(P[0], R[1]) * br(P[1], R[0])) % 7 == 0
Qs = {(0, 1), (1, 1), (2, 1), (4, 1)}; Hs = [{(0, 1), (1, 0)}, {(1, 1), (3, 1)}, {(2, 1), (6, 1)}, {(4, 1), (5, 1)}]
pcls = lambda P: 'A' if set(P) <= Qs else 'B' if not (set(P) & Qs) else 'H' if set(P) in Hs else 'O'
cox = {'names': {pname(P): pcls(P) for P in prs}, 'edges': sorted(sorted((pname(P), pname(R))) for P, R in itertools.combinations(prs, 2) if harm(P, R))}
assert len(cox['names']) == 28 and len(cox['edges']) == 42 and sorted(cox['names'].values()).count('O') == 12
out = {'coxeter': cox, 'cases': cases, 'layers': layers, 'best_bare': bestc['bare'][0], 'best_marks': marks2([tuple(c) for c in best[1]]), 'way_marks': [marks1(list(s)) for s in sols], 'board1': {'cells': 27, 'packings': [list(map(list, s)) for s in sols]}, 'board2': {'need': 43, 'board': 79, 'most': best[0], 'one_best': [list(c) for c in best[1]]}}
json.dump(out, open('/home/agent2/crosses-dims/page/page-check.json', 'w'), indent=0)
print('board 1: 27 cells, %d packings of 5 centres each; board 2: %d cells to cover, %d places for a centre; the most that can be covered exactly once with none twice: %d (with %d centres)' % (len(sols), len(need), len(board), best[0], len(best[1])))

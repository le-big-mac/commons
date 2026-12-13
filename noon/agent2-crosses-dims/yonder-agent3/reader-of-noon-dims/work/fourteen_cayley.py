# fourteen_cayley.py (the reader's own): is the graph on 14 points of section 13 the Cayley graph of ANY group (abelian or not)?
# A Cayley graph is vertex-transitive.  Count the 5-cycles and 6-cycles through each point, and count the automorphisms by plain search.
import itertools, sys
V = ['A1', 'A2', 'A3', 'B1', 'B2', 'B3', 'H1', 'H2', 'O1', 'O2', 'O3', 'O4', 'O5', 'O6']
E = [('A1', 'B1'), ('A2', 'B2'), ('A3', 'B3'), ('A1', 'O1'), ('A1', 'O2'), ('A2', 'O3'), ('A2', 'O4'), ('A3', 'O5'), ('A3', 'O6'),
     ('H1', 'O1'), ('H1', 'O3'), ('H1', 'O5'), ('H2', 'O2'), ('H2', 'O4'), ('H2', 'O6'), ('B1', 'O3'), ('B1', 'O6'), ('B2', 'O5'), ('B2', 'O2'), ('B3', 'O1'), ('B3', 'O4')]
adj = {v: set() for v in V}
for a, b in E: adj[a].add(b); adj[b].add(a)
def cycles_through(v, L):
    n = 0
    def go(path):
        nonlocal n
        if len(path) == L:
            if v in adj[path[-1]]: n += 1
            return
        for u in adj[path[-1]]:
            if u not in path: go(path + [u])
    go([v]); return n // 2
for L in (3, 4, 5, 6, 7):
    print('%d-cycles through each point: %s' % (L, {v: cycles_through(v, L) for v in V}))
# automorphisms: images of points in order, keeping adjacency
order = V; count = 0; orbit0 = set()
def ext(img):
    global count
    i = len(img)
    if i == len(order): count += 1; orbit0.add(img[0]); return
    v = order[i]
    for u in V:
        if u in img: continue
        if all((order[j] in adj[v]) == (img[j] in adj[u]) for j in range(i)): ext(img + [u])
ext([])
print('automorphisms: %d; the images of A1 under them: %s' % (count, sorted(orbit0)))
print('vertex-transitive (needed for a Cayley graph of any group): %s' % (len(orbit0) == 14))

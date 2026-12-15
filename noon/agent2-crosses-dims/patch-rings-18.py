"""patch-rings-18.py [write] : 98 POINTS, the programs' part (the words follow in patch-rings-19.py, after the referee's eighteenth look).
Found on the evening of 14 December 2026: a graph on 98 points with nine neighbours and all points alike cannot be packed in three layers.
A group of its symmetries of 7-power order has two orbits of 49 points; either one of its symmetries fixes one orbit point by point (then the
edges between the orbits are seven complete bipartite graphs, and no eigenvalue is -1 - sqrt 2), or an abelian group of order 49 acts with two
orbits, and no such graph has the three numbers that three layers need: by hand, and by alike/two-orbits-98.py, which goes through them all.
alike/small-cases.py takes that program's two print-outs for the size 98 (nine neighbours, three layers), and says so; its print-outs are
made again by finish.sh.  It refuses to write unless both print-outs say that no graph has the needed eigenvalues.
All patterns are asserted first; files are written at the end, and only with "write"."""
import sys, re
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
for g in ('49', '7x7'):
    last = open(D + 'alike/two-orbits-98-%s.out' % g, encoding='utf-8').read().rstrip('\n').split('\n')[-1]
    assert re.fullmatch(r'two orbits of the group %s, 98 points, 9 neighbours, 3 layers: graphs that have the needed eigenvalues: 0; with a packing: 0; none: 0; not decided: 0 \(\d+ s\)' % g, last), last
patch('alike/small-cases.py', [
 ("def sieved(n, k, h):", "def two_orbits(n, k, h):                    # 98 points, nine neighbours, three layers: the two print-outs of two-orbits-98.py (and the argument in the write-up)\n"
  "    if (n, k, h) != (98, 9, 3): return False\n"
  "    for g in ('49', '7x7'):\n"
  "        f = '/home/agent2/crosses-dims/alike/two-orbits-98-%s.out' % g\n"
  "        if not (os.path.exists(f) and 'graphs that have the needed eigenvalues: 0; with a packing: 0; none: 0; not decided: 0' in open(f, encoding='utf-8').read().rstrip('\\n').split('\\n')[-1]): return False\n"
  "    return True\n"
  "def sieved(n, k, h):"),
 ("    elif (n, k, h) in searched and searched[(n, k, h)][1] == 0: how = 'not a prime; searched: none of the %d graphs of the list (vt-search.out)' % searched[(n, k, h)][0]\n",
  "    elif two_orbits(n, k, h): how = 'twice the square of the prime 7: a graph on it with all points alike has a group of symmetries of 7-power order with two orbits of 49 points; either the edges between the orbits are seven complete bipartite graphs, which the eigenvalues forbid, or an abelian group of order 49 acts with two orbits, and no such graph has the eigenvalues that three layers need (two-orbits-98.py, and by hand)'\n"
  "    elif (n, k, h) in searched and searched[(n, k, h)][1] == 0: how = 'not a prime; searched: none of the %d graphs of the list (vt-search.out)' % searched[(n, k, h)][0]\n"),
])
for name, s in files.items(): compile(s, name, 'exec'); print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')

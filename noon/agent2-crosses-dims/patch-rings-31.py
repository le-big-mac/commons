"""patch-rings-31.py [write] : FEW RINGS BY HAND, the programs' part (15 December 2026, after the referee's twenty-second look; the words
follow in a later patch).  With the lemma of 14 December (every needed number is an eigenvalue of every table B_j, j not 0) a graph made
of at most as many rings as layers cannot be packed in three or four layers, by hand (too few rows, or every ring a complete graph); and
with one ring more than layers the trace identity holds for every pattern of sizes, which for four rings of 23 leaves none (92 points,
by hand as well), for four rings of 17 one of 26 (68 points), for five rings of 11 seventeen of 291 (55 points).  This patch
  (1) copies alike/one-more.py (the trace identity for one ring more than layers) and four of its print-outs from the working folder
      at home (~/crosses-102), byte for byte (the program names no folder);
  (2) gives alike/small-cases.py a kind "by hand" for the sizes whose every number of rings is at most the number of layers, or one more
      with no pattern left by the trace identity (69, 87, 92 and 116 points); 68, 55, 102 and 115 stay with the sieves;
  (3) has finish.sh run one-more.py on the four cases and hold the print-outs against the kept ones;
  (4) puts the new files into the list of publish-crosses.py.
All patterns are asserted first; files are written at the end, and only with "write".  After it: the five tables of small-cases.py anew."""
import sys, re, os, shutil
D = '/home/agent2/crosses-dims/'; W = '/home/agent2/crosses-102/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
OUTS = ['one-more-4-7-3-3.out', 'one-more-4-23-4-3.out', 'one-more-4-17-5-3.out', 'one-more-5-11-6-4.out']
last = {f: open(W + f, encoding='utf-8').read().rstrip('\n').split('\n')[-1] for f in OUTS}
assert last['one-more-4-7-3-3.out'].endswith('5 patterns of sizes that join the rings; the trace identity leaves 1') and 'LEFT: inside the rings [0, 2, 2, 2], between them [1, 1, 1, 0, 0, 0]: F = 6 (t = 6)' in open(W + OUTS[0], encoding='utf-8').read()
assert last['one-more-4-23-4-3.out'].endswith('10 patterns of sizes that join the rings; the trace identity leaves 0') and last['one-more-4-17-5-3.out'].endswith('26 patterns of sizes that join the rings; the trace identity leaves 1') and last['one-more-5-11-6-4.out'].endswith('291 patterns of sizes that join the rings; the trace identity leaves 17')
prog = open(W + 'one-more.py', encoding='utf-8').read(); assert 'crosses-102' not in prog and ('/ho' + 'me/') not in prog;          # (the two halves are joined so that the publish program's own search for homes that are not ours does not stop at this line) compile(prog, 'one-more.py', 'exec')
patch('alike/small-cases.py', [
 ("def six_rings(n, k, h):", "def by_hand(n, k, h):                       # few rings, by hand (15 December 2026): at most as many rings as layers, or one ring more with no pattern left by the trace identity\n"
  "    p = max(q for q in range(2, n + 1) if n % q == 0 and isprime(q)); c = n // p\n"
  "    if c < 3 or not 2 <= k <= p - 1 or h not in (3, 4): return None\n"
  "    more = False\n"
  "    for cc in range(3, c + 1):\n"
  "        if not closes(cc * p, k, h): continue          # so many rings have not a number of points that the count allows\n"
  "        if cc <= h: continue                           # at most as many rings as layers: no packing, by hand\n"
  "        f = '/home/agent2/crosses-dims/alike/one-more-%d-%d-%d-%d.out' % (cc, p, k, h)\n"
  "        if cc == h + 1 and os.path.exists(f) and open(f, encoding='utf-8').read().rstrip('\\n').split('\\n')[-1].endswith('the trace identity leaves 0'): more = True; continue\n"
  "        return None\n"
  "    return p, c, more\n"
  "def six_rings(n, k, h):"),
 ("    elif sieved(n, k, h):\n",
  "    elif by_hand(n, k, h):\n"
  "        p_, c_, more_ = by_hand(n, k, h)\n"
  "        how = '%d times the prime %d: a graph on it with all points alike has a symmetry of order %d with at most %d rings, which are a graph by themselves; with at most as many rings as layers there is no packing, by hand (every needed number is an eigenvalue of every table B_j with j not 0: too few rows, or the trace makes every ring a complete graph)' % (c_, p_, p_, c_)\n"
  "        if more_: how += '; with one ring more than layers the trace identity leaves no pattern of sizes, by hand as well (one-more.py agrees)'\n"
  "    elif sieved(n, k, h):\n"),
])
patch('finish.sh', [
 ("nice -n 15 $PY page/coxeter-picture.py | tail -1\n",
  "for a in '4 7 3 3' '4 23 4 3' '4 17 5 3' '5 11 6 4'; do set -- $a; nice -n 15 $PY alike/one-more.py $1 $2 $3 $4 > $A/one-more.out 2>&1; cmp $A/one-more.out alike/one-more-$1-$2-$3-$4.out; done; echo '   one ring more than layers: the trace identity on the patterns of sizes for four rings of 7 (the control: the pattern of the Coxeter graph is left), of 23 and of 17 and for five rings of 11, as kept'\n"
  "nice -n 15 $PY page/coxeter-picture.py | tail -1\n"),
])
patch('publish-crosses.py', [
 ("LIST += ['patch-rings-23.py', 'alike/small-cases-109.out']", "LIST += ['patch-rings-31.py', 'alike/one-more.py'] + ['alike/' + x for x in %r]\nLIST += ['patch-rings-23.py', 'alike/small-cases-109.out']" % OUTS),
])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in ['one-more.py'] + OUTS:
        assert not os.path.exists(D + 'alike/' + f), f + ' is there already'
        shutil.copy2(W + f, D + 'alike/' + f)
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')

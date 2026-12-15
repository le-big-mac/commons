"""patch-brute.py [write] : ringsq.py gets the option `brute`: instead of the C program, the SAME slots with the SAME lists of sets are
run through by numpy in floating point (the determinants of the whole C by C tables, in batches, as rings2.py does it), and the graphs
with every determinant below 1e-7 are handed on as those that pass.  It is slow (some hundred thousand graphs a second) and shares
nothing with ringsq.c but the lists; it is there to hold the C program against on single patterns of a large case (pattern=..).
All patterns are asserted first; the file is written at the end, with "write"."""
import sys
P1 = '/home/agent2/crosses-dims/alike/ringsq/ringsq.py'; s = open(P1, encoding='utf-8').read()
R = [
 ("QUIET = 'quiet' in OPT; OLDRULE = 'oldrule' in OPT\n", "QUIET = 'quiet' in OPT; OLDRULE = 'oldrule' in OPT; BRUTE = 'brute' in OPT\n"),
 ("assert all(o in ('dry', 'nomult', 'noring', 'quiet', 'oldrule') or", "assert all(o in ('dry', 'nomult', 'noring', 'quiet', 'oldrule', 'brute') or"),
 ("# options: dry (plans and reckoned times only), nomult, noring, oldrule, tree=greedy", "# options: dry (plans and reckoned times only), brute (numpy in floating point instead of the C program: slow, for tests), nomult, noring, oldrule, tree=greedy"),
 ("    with open(name + '.in') as fi, open(name + '.out', 'w') as fo: rc = subprocess.run([os.path.join(HERE, 'ringsq')], stdin=fi, stdout=fo).returncode\n"
  "    assert rc == 0, 'ringsq ended with %d' % rc\n"
  "    lines = open(name + '.out').read().split('\\n'); done = next(x for x in lines if x.startswith('DONE')).split(); leaves, graphs, npass, singl, first0 = (int(x) for x in done[1:])\n"
  "    if NPART == 1: assert graphs == pl['count'], (graphs, pl['count'])\n"
  "    hits = [[int(x) for x in ln.split()[1:]] for ln in lines if ln.startswith('P ')]; assert len(hits) == npass, 'more passes than were printed'\n",
  "    if BRUTE:\n"
  "        assert NPART == 1; sizes = [len(u) for u in pl['use']]; graphs = pl['count']; hits = []; singl = 0; CHUNK = 200000\n"
  "        fv = [np.array([sum(wf ** x for x in sets_of(sl[0], sl[3])[0][i]) for i in u]) for sl, u in zip(pl['slots'], pl['use'])]\n"
  "        for lo in range(0, graphs, CHUNK):\n"
  "            rem = np.arange(lo, min(graphs, lo + CHUNK)); which = []\n"
  "            for sz in sizes: which.append(rem % sz); rem = rem // sz\n"
  "            B = np.zeros((len(which[0]), C, C), dtype=complex)\n"
  "            for (kind, a, b, size), vals, q in zip(pl['slots'], fv, which):\n"
  "                if a == b: B[:, a, a] = vals[q].real\n"
  "                else: B[:, a, b] = vals[q]; B[:, b, a] = np.conj(vals[q])\n"
  "            worst = np.zeros(len(which[0]))\n"
  "            for _, f in need: worst = np.maximum(worst, np.abs(np.linalg.det(B - f * np.eye(C)[None])))\n"
  "            for r in np.nonzero(worst < 1e-7)[0]: hits.append([int(q[r]) for q in which] + ([] if pl['hasl'] else [-1]))\n"
  "        npass = len(hits)\n"
  "    else:\n"
  "        with open(name + '.in') as fi, open(name + '.out', 'w') as fo: rc = subprocess.run([os.path.join(HERE, 'ringsq')], stdin=fi, stdout=fo).returncode\n"
  "        assert rc == 0, 'ringsq ended with %d' % rc\n"
  "        lines = open(name + '.out').read().split('\\n'); done = next(x for x in lines if x.startswith('DONE')).split(); leaves, graphs, npass, singl, first0 = (int(x) for x in done[1:])\n"
  "        if NPART == 1: assert graphs == pl['count'], (graphs, pl['count'])\n"
  "        hits = [[int(x) for x in ln.split()[1:]] for ln in lines if ln.startswith('P ')]; assert len(hits) == npass, 'more passes than were printed'\n"),
 ("    print(head + '%s; put through: %d; pass modulo Q: %d;", "    print(head + '%s; put through: %d; pass %s: %d;"),
 ("          % ('' if NPART == 1 else ' (part %d of %d)' % (IPART + 1, NPART), graphs, npass, passf,", "          % ('' if NPART == 1 else ' (part %d of %d)' % (IPART + 1, NPART), graphs, 'by numpy (brute)' if BRUTE else 'modulo Q', npass, passf,"),
]
for a, b in R: assert s.count(a) == 1, 'not found once: ' + a[:70]
for a, b in R: s = s.replace(a, b)
compile(s, 'ringsq.py', 'exec'); print('ringsq.py: %d patterns found' % len(R))
if len(sys.argv) > 1 and sys.argv[1] == 'write': open(P1, 'w', encoding='utf-8').write(s); print('written')

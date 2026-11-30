"""one-off edit of mkpart3.py: the runs on one line."""
p = 'mkpart3.py'; s = open(p).read()
old1 = """    runs.append('- `%s` (mode %s, seed %s, %s s): %d multisets; lines FAIL: %d; lines HYPFAIL: %d; lines RECORD: %d' % (f, m.group(1), m.group(2), m.group(6), n, nfail, nhyp, nrec))"""
new1 = """    runs.append('%s %s (%s s): %d' % (m.group(1), m.group(2), m.group(6), n)); lines3 = [a + b for a, b in zip(lines3, (nfail, nhyp, nrec))]"""
old2 = """for r in runs: print(r)"""
new2 = """print('The runs (mode, seed, seconds: multisets; outputs `test20-MODE-SEED.out`): ' + '; '.join(runs) + '. Lines FAIL, HYPFAIL, RECORD in all these outputs together: %d, %d, %d.' % tuple(lines3))"""
old3 = """tot = 0; fa = Counter(); hy = Counter(); runs = []; cases = {}; largest = {}"""
new3 = """tot = 0; fa = Counter(); hy = Counter(); runs = []; cases = {}; largest = {}; lines3 = [0, 0, 0]"""
for o, n_ in ((old1, new1), (old2, new2), (old3, new3)):
    assert s.count(o) == 1, o[:50]; s = s.replace(o, n_)
open(p, 'w').write(s); print('mkpart3.py edited (runs on one line)')

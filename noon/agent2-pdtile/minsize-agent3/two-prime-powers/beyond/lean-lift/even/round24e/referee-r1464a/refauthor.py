# Referee's recount of the author's pairs: every line "case ... largest |PP| met N ... on Z_n X = [...] Y = [...]"
# of the author's output files (read as data) goes through refpairs.analyse (my counter, my assertions);
# the author's number N is compared with my count.
import re, sys, glob, time
import refpairs as R

t0 = time.time()
files = sorted(glob.glob('../r1464/t_pairs24-*.out') + glob.glob('../r1464/deep644-*.out') + glob.glob('../r1464/named2.out'))
pat = re.compile(r'case (.*?)\s+checked\s+(\d+)\s+largest \|PP\| met\s+(\d+).*?frame there\s+(\d+)\s+number of the case\s+(\d+)\s+on Z_(\d+) X = \[(.*?)\] Y = \[(.*?)\]')
seen = {}
nlines = 0
for f in files:
    for line in open(f, encoding='utf-8'):
        m = pat.search(line)
        if not m:
            continue
        nlines += 1
        case = m.group(1).strip()
        theirs = int(m.group(3))
        n = int(m.group(6))
        X = [int(x) for x in m.group(7).split(',')]
        Y = [int(x) for x in m.group(8).split(',')]
        key = (n, tuple(X), tuple(Y))
        if key in seen:
            mine = seen[key]
        else:
            res = R.analyse(X, Y, n)
            R.record(res, X, Y, n)
            mine = res[0]
            seen[key] = mine
        if mine != theirs:
            print('DIFFERS: %s: the author has %d, my count %d, on Z_%d X=%s Y=%s (%s)' % (case, theirs, mine, n, X, Y, f))
diff = 0
print('lines of the author\'s outputs read: %d in %d files; different pairs (X, Y) recounted: %d; %.0f s' % (nlines, len(files), len(seen), time.time() - t0))
R.report()

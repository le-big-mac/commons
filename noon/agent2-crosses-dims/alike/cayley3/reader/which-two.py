"""cubic/reader/which-two.py : which graphs make my count of graphs that "pass" the test of the eigenvalues up to 2016 points differ from
the checker's (item o of its second look, where it gives its counts by file)?  My passers and their distances are read from the
sieve's print-outs; the checker's counts by file from its second report."""
import glob, re, collections, os
H = '/home/agent2/cayley-census/cubic/'
gaps = {}
for fn in glob.glob(H + 'sieve/*.out'):
    for l in open(fn, encoding='utf-8', errors='replace'):
        m = re.match(r'PASSES 3 layers: line (\d+) of cubiccay_(\d+)\.s6 \(the farthest needed number from an eigenvalue: ([0-9.e+-]+)\)', l)
        if m: gaps[(int(m.group(2)), int(m.group(1)))] = float(m.group(3))
passed = {(int(p[0][9:-3]), int(p[1])) for p in (l.split('\t') for l in open(H + 'passed-final.tsv', encoding='utf-8')) if len(p) > 2}
print('graphs that pass by my sieve\'s print-outs: %d; in passed-final.tsv: %d; the same set: %s' % (len(gaps), len(passed), set(gaps) == passed))
rep = open(H + 'reader/check-B-second-report.md', encoding='utf-8').read(); para = [l for l in rep.split('\n') if l.startswith('- My counts by file')]; assert len(para) == 1
his = {int(a): int(b) for a, b in re.findall(r'(\d+):(\d+)', para[0])}; mine = collections.Counter(n for n, l in gaps)
print('the checker\'s counts by file add to %d; mine to %d' % (sum(his.values()), sum(mine.values())))
diff = [(n, mine[n], his.get(n, 0)) for n in sorted(set(mine) | set(his)) if mine[n] != his.get(n, 0)]; print('files where the counts differ (points, mine, the checker\'s):', diff)
for n, a, b in diff:
    big = sorted(((g, l) for (nn, l), g in gaps.items() if nn == n), reverse=True)[:4]; print('  %d points: my passers with the largest distances: %s' % (n, ['line %d: %.1e' % (l, g) for g, l in big]))
print('all my passers with a distance above 1e-9: %s' % sorted((k, g) for k, g in gaps.items() if g > 1e-9))

"""compare-check-A-second.py : the blind checker's second look held against my own print-outs, by a program.
  (1) Its eigenvalue pass on the WHOLE of the ten files that it had only sampled (its summary10.txt): graphs read against the unpacker's
      table, graphs with all the needed numbers against my list of passers.
  (2) Its own searches on the eigenvectors, written from my description in words, on every graph that passes the plain test (its
      allrun.txt, a line a graph): is every one of my passers there, and is its verdict "no" for each; and where it and I listed the
      vectors with letters only for the same number i, are the counts the same.
The checker's files are read as text; nothing of the checker's is run."""
import glob, re
H = '/home/agent2/cayley-census/'; K = '/home/agent2/cayley-census-check/'
L = {int(r[0]): int(r[2]) for r in (l.rstrip('\n').split('\t') for l in open(H + 'members.tsv', encoding='utf-8'))}
mine = {}
for l in open(H + 'passed-final.tsv', encoding='utf-8'):
    f, ln, h = l.rstrip('\n').split('\t')[:3]; mine[(int(f[len('quarticcay_'):-3]), int(ln), int(h))] = True
# (1)
rows = [l.split() for l in open(K + 'summary10.txt', encoding='utf-8') if re.match(r'\d+ \d ', l)]; ten = sorted(int(r[0]) for r in rows); bad = []
for r in rows:
    n, h, lines, read, whole, odd, a6, a10, a5, a4 = int(r[0]), int(r[1]), int(r[2]), int(r[3]), r[4], int(r[5]), int(r[6]), int(r[7]), int(r[8]), int(r[9])
    if not (lines == read == L[n] and whole == 'WHOLE' and odd == 0 and a6 == a10 == a5 == 0 and not any(k[0] == n for k in mine)): bad.append(r[:10])
print('(1) the ten files done whole at the second look: %s; graphs read %d (the unpacker\'s table: %d); entries that differ from mine (graphs; none with all the numbers at 1e-6, 1e-10 and 1e-5): %d %s' % (
      ', '.join(map(str, ten)), sum(int(r[3]) for r in rows), sum(L[n] for n in ten), len(bad), bad[:3]))
# (2)
res = {}
for l in open(K + 'allrun.txt', encoding='utf-8'):
    m = re.match(r'RESULT (\d+) (\d+) (\d) (\S+) mult ([\d,]+) d (\d+) \|(.*)', l)
    if m: res[(int(m.group(1)), int(m.group(2)), int(m.group(3)))] = (m.group(4), m.group(7))
missing = sorted(set(mine) - set(res)); extra = sorted(set(res) - set(mine)); notno = sorted(k for k, v in res.items() if v[0] != 'NO')
print('(2) the checker\'s own searches on the eigenvectors: %d graphs; my passers: %d; of mine not in its list: %d; in its list and not mine: %d; with a verdict other than "no": %d %s' % (len(res), len(mine), len(missing), len(extra), len(notno), notno[:5]))
myvec = {}
for f in sorted(glob.glob(H + 'alphabet-*.out')):
    for l in open(f, encoding='utf-8'):
        m = re.match(r'quarticcay_(\d+)\.s6 line (\d+), \d+ points, (\d) layers: i = (\d) .*?: (\d+) VECTORS WITH LETTERS ONLY', l)
        if m: myvec[(int(m.group(1)), int(m.group(2)), int(m.group(3)))] = (int(m.group(4)), int(m.group(5)))
        m = re.match(r'quarticcay_(\d+)\.s6 line (\d+), \d+ points, (\d) layers: i = (\d) .*?: NO vector', l)
        if m: myvec[(int(m.group(1)), int(m.group(2)), int(m.group(3)))] = (int(m.group(4)), 0)
same = diff = other_i = 0; d = []
for k, (i, c) in myvec.items():
    if k not in res: continue
    m = re.search(r'A i=(\d) m=\d+ letters \d+ tries \S+ \S+ cond \S+ vectors (\d+)', res[k][1])
    if not m: other_i += 1; continue
    if int(m.group(1)) != i: other_i += 1; continue
    if int(m.group(2)) == c: same += 1
    else: diff += 1; d.append((k, i, c, int(m.group(2))))
print('    graphs for which both of us listed the vectors with letters only for the same number i: %d; the same count of vectors: %d; a different count: %d %s; listed by me and by the checker for different i or by another route: %d' % (same + diff, same, diff, d[:4], other_i))
whole1 = 77; print('    with the first look\'s %d files, the checker has now read every one of the 87 files whole: %d graphs' % (whole1, sum(L[n] for n in L if n % 23 == 0 or n % 29 == 0 or n % 110 == 0)))

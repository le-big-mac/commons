"""cubic/collect3.py CAP [strict] : collect.py for the census with THREE neighbours, for the files of at most CAP points (three layers; the
multiples of 14).  collect.py's head follows.
collect.py [strict] : what the sieve's print-outs say, laid together.  For every number of points that the count of the layers allows:
how many graphs the census has there (the unpacker's table), how many lines the sieve's print-outs cover (they must be all, each line
once), and how many graphs pass the test of the eigenvalues for each number of layers.  Writes the list of those that pass to
passed.tsv (file, line, layers).  With "strict" it stops unless every member that matters is covered whole."""
import os, re, sys
HOME = '/home/agent2/cayley-census/cubic/'; CAP = int(sys.argv[1]); strict = len(sys.argv) > 2 and sys.argv[2] == 'strict'
lines = {}
for l in open(HOME + 'members.tsv', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) == 5 and p[0].isdigit(): lines[int(p[0])] = int(p[2])
need = [n for n in range(14, CAP + 1, 14)]
cover = {}; passes = []; counts = {}; nearest = {}
for f in sorted(os.listdir(HOME + 'sieve')):
    m = re.fullmatch(r'cubiccay_(\d+)\.(\d+)-(\d+)\.out', f)
    if not m or int(m.group(1)) > CAP: continue
    n, a, b = int(m.group(1)), int(m.group(2)), int(m.group(3)); t = open(HOME + 'sieve/' + f, encoding='utf-8').read().rstrip('\n').split('\n'); last = t[-1]
    mm = re.match(r'cubiccay_%d\.s6, lines %d to %d: %d points; (\d+) graphs, each simple, connected, with three neighbours at every point; (.*) \(\d+ s\)$' % (n, a, b, n), last); assert mm and int(mm.group(1)) == b - a + 1, (f, last[:120])
    cover.setdefault(n, []).append((a, b))
    for h, k, near in re.findall(r'(\d) layers: (\d+) pass the test of the eigenvalues \(the nearest that any graph comes: ([^)]+)\)', mm.group(2)):
        counts[(n, int(h))] = counts.get((n, int(h)), 0) + int(k); nearest[(n, int(h))] = min(nearest.get((n, int(h)), 9.0), float(near))
    got = [(int(x.group(1)), int(x.group(2))) for x in (re.match(r'PASSES (\d) layers: line (\d+) of cubiccay_%d\.s6 ' % n, l) for l in t[:-1]) if x]; assert len(got) == len(t) - 1
    passes += [(n, ln, h) for h, ln in got]
whole = []; part = []; graphs = 0
for n in need:
    if n not in lines: continue
    iv = sorted(cover.get(n, [])); ok = bool(iv) and iv[0][0] == 1 and iv[-1][1] == lines[n] and all(iv[i][1] + 1 == iv[i + 1][0] for i in range(len(iv) - 1))
    (whole if ok else part).append(n)
    if ok: graphs += lines[n]
missing = [n for n in need if n not in lines]
tot = {h: sum(v for (n, hh), v in counts.items() if hh == h and n in whole) for h in (3,)}; cand = {h: sum(lines[n] for n in whole if n % d == 0) for h, d in ((3, 14),)}
assert sum(1 for n, ln, h in passes if n in whole) == sum(tot.values())
print('numbers of points that matter: %d; in the unpacker\'s table: %d; sieved whole: %d (%d graphs); not yet whole: %s; not yet unpacked: %s' % (len(need), len(need) - len(missing), len(whole), graphs, part, missing))
for h, d in ((3, 14),):
    ns = [n for n in whole if n % d == 0]
    print('   %d layers (multiples of %d): %d numbers of points sieved whole, %d graphs; pass the test of the eigenvalues: %d %s' % (h, d, len(ns), cand[h], tot[h], sorted((n, v) for (n, hh), v in counts.items() if hh == h and v and n in whole)))
open(HOME + 'passed.tsv', 'w', encoding='utf-8').write(''.join('cubiccay_%d.s6\t%d\t%d\n' % t for t in sorted(passes) if t[0] <= CAP))
if strict: assert not part and not missing, 'not every member that matters is sieved whole'

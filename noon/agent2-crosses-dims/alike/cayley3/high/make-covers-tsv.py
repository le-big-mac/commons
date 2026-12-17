"""cubic/high/make-covers-tsv.py : covers.tsv for the scorer (points, line, word) for EVERY filled graph above 2016 points of the tally
(tally.tsv, made by tally5000.py): the word of the covering search onto the Coxeter graph ("covers CVT[28,6]", "does NOT cover
CVT[28,6]" or "GAVE UP CVT[28,6]"), read from the searches' print-outs in this folder (the Python search: covers-cox.out,
covers-cox-alpha.out; the same search in C: covers-cox*.by-c.out).  For a filled graph that has no line yet (a filling found by a
later run) the C search is run here on its filling's file and its line is kept in covers-cox-late.by-c.out.  Two print-outs must
not contradict each other on a graph.  Also writes covers-sources.tsv: for the graphs that do not cover the Coxeter graph, what the
searches onto the two other sources said (CVT[364,77], CVT[728,174]), where they were run."""
import glob, os, re, subprocess, sys
H = '/home/agent2/cayley-census/cubic/'; D = H + 'high/'
rows = [l.rstrip('\n').split('\t') for l in open(D + 'tally.tsv', encoding='utf-8')][1:]; F = [(int(r[0]), int(r[1])) for r in rows if r[5] == 'FILLED']
pat = re.compile(r'(?m)^cubiccay_(\d+)\.s6 line (\d+) \(\d+ points\): (covers|does NOT cover|GAVE UP) CVT\[(\d+),(\d+)\]')
def read(files, target):
    W = {}
    for f in files:
        for n, l, w, tn, ti in pat.findall(open(f, encoding='utf-8').read()):
            if (int(tn), int(ti)) != target: continue
            k = (int(n), int(l)); assert W.get(k, w) == w or 'GAVE UP' in (W[k], w), ('TWO PRINT-OUTS CONTRADICT EACH OTHER', k, f)
            if W.get(k) in (None, 'GAVE UP'): W[k] = w
    return W
cox_files = [D + 'covers-cox.out', D + 'covers-cox-alpha.out'] + sorted(glob.glob(D + 'covers-cox*.by-c.out')) + sorted(glob.glob(D + 'covers-cox-rest-[0-3].out'))
W = read([f for f in cox_files if os.path.exists(f)], (28, 6)); late = [k for k in F if k not in W]
if late:
    files = []
    for n, l in late:
        c = [p for p in (H + 'found/cubiccay_%d.line-%d.h-3.packing.json' % (n, l), H + 'found-alpha/cubiccay_%d.line-%d.h-3.packing.json' % (n, l), H + 'found-alpha2/cubiccay_%d.line-%d.h-3.packing.json' % (n, l), H + 'found-colour/cubiccay_%d.line-%d.h-3.packing.json' % (n, l)) if os.path.exists(p)]
        assert c, ('a filled graph without a filling\'s file', n, l); files.append(c[0])
    r = subprocess.run([sys.executable, '-I', H + 'covers-cox-c.py', '5000000'] + files, capture_output=True, text=True); assert r.returncode == 0, r.stderr[-400:]
    open(D + 'covers-cox-late.by-c.out', 'a', encoding='utf-8').write(r.stdout); W = read([f for f in cox_files if os.path.exists(f)] + [D + 'covers-cox-late.by-c.out'], (28, 6))
assert all(k in W for k in F), [k for k in F if k not in W][:5]
open(D + 'covers.tsv', 'w', encoding='utf-8').write(''.join('%d\t%d\t%s CVT[28,6]\n' % (n, l, W[(n, l)]) for n, l in sorted(F)))
other = [D + '../covers-2184.out', D + '../vt/covers-2184.out', D + 'covers-4368.out'] + sorted(glob.glob(D + 'covers-4368b-[0-9].out')) + sorted(glob.glob(D + 'covers-other-*.out'))
A = read([f for f in other if os.path.exists(f)], (364, 77)); B = read([f for f in other if os.path.exists(f)], (728, 174)); notcox = sorted(k for k in F if W[k] == 'does NOT cover')
with open(D + 'covers-sources.tsv', 'w', encoding='utf-8') as out:
    out.write('points\tline\tCVT[364,77]\tCVT[728,174]\n')
    for n, l in notcox: out.write('%d\t%d\t%s\t%s\n' % (n, l, A.get((n, l), 'cannot (the number of points is no multiple of 364)' if n % 364 else 'NOT TRIED'), B.get((n, l), 'cannot (the number of points is no multiple of 728)' if n % 728 else 'NOT TRIED')))
import collections
c = collections.Counter(W[k] for k in F); a = sum(1 for k in notcox if A.get(k) == 'covers'); b = sum(1 for k in notcox if B.get(k) == 'covers'); nt = [k for k in notcox if (k[0] % 364 == 0 and k not in A) or (k[0] % 728 == 0 and k not in B)]
none = [k for k in notcox if A.get(k) != 'covers' and B.get(k) != 'covers' and k not in nt]
print('filled graphs above 2016 points: %d; cover the Coxeter graph: %d; do not: %d; the search gave up: %d (late lines made now: %d)' % (len(F), c['covers'], c['does NOT cover'], c['GAVE UP'], len(late)))
print('of those that do not: cover the source on 364 points: %d; the source on 728 points: %d; neither: %d %s; not tried against a source their size allows: %d %s' % (a, b, len(none), none, len(nt), nt))

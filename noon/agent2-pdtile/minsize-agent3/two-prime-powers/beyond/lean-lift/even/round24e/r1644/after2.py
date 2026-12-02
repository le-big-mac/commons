"""Role R1644, after the reports: the added statements against the counts ALREADY ON FILE (no multiset is counted here;
the outputs of the runs (a) to (g2) and of the named multisets are read).  ASSERTED:
 (1) no counted multiset has more than 500818 bad signings outside sum 0 (the statement on the row's largest count)
 (2) in the runs (g), (g2) (main placement, B one full group at 7): |R| + |A(B)| <= 2312 for EVERY list, and
     |R| <= the largest W of the list (128, 256, 256, 512, 480, 264, 232)
 (3) in the runs (b), (e), every line with both unions heavy: S' outside N'(B) at most the bound of Lemma S (a)
     WITHOUT its term 2 (referee r1644b's 2.3)
usage: after2.py"""
import re, glob
import arith1644 as ar, after1644 as af
def rd(p): return open(p, encoding='utf-8').read()
files = ['run_a.out', 'named.out', 'run_b-1.out', 'run_b-2.out', 'run_c-1.out', 'run_d-d1.out', 'run_d-d4.out', 'run_d-d5.out', 'run_d-d6.out', 'run_e-1.out', 'run_f-1.out', 'run_g-1.out', 'run_g2-1.out', 'run_h.out']
n1 = 0; top = 0; where = None
for f in files:
    for ln in rd(f).split('\n'):
        m = re.search(r'outside sum 0 (\d+) = ', ln) or re.search(r'(\d+) outside sum 0 = E', ln) or re.search(r'^7:.*outside sum 0 (\d+);', ln)
        if m:
            v = int(m.group(1)); n1 += 1
            assert v <= 500818, (f, ln[:80])
            if v > top: top, where = v, f
d2 = rd('run_d-d2.out'); m = re.search(r'counts met: \[\((\d+), 144\)\]', d2); assert m and int(m.group(1)) <= 500818; n1 += 144
print('(1) %d counts on file, none above 500818; the largest is %d (in %s)' % (n1, top, where))
assert top == 500818
WMAX = dict(zip(af.LISTS7, [128, 256, 256, 512, 480, 264, 232]))
n2 = 0; mx = {}
for f in ('run_g-1.out', 'run_g2-1.out'):
    for ln in rd(f).split('\n'):
        if not ln.startswith('7:('): continue
        t7 = tuple(int(x) for x in re.match(r'7:\(([0-9,]+)\)', ln).group(1).split(','))
        R = int(re.search(r'not pure on both sides (\d+);', ln).group(1)); AB = int(re.search(r'\|A\(B\)\| (\d+);', ln).group(1)); tog = int(re.search(r'together (\d+);', ln).group(1))
        assert tog == R + AB <= 2312, ln[:100]
        if t7 in WMAX: assert R <= WMAX[t7], ln[:100]
        mx[t7] = max(mx.get(t7, 0), R); n2 += 1
print('(2) %d multisets of the runs (g), (g2): |R| + |A(B)| <= 2312 in each; largest |R| met by list of 7: %s' % (n2, '; '.join('%s %d' % (str(t).replace(' ', ''), mx[t]) for t in sorted(mx, key=lambda t: (-max(t), t)))))
n3 = 0; eq = 0
for f in ('run_b-1.out', 'run_b-2.out', 'run_e-1.out'):
    for ln in rd(f).split('\n'):
        m = re.match(r'\(([0-9,]+)\) y=(\d{5}) z=(\d{5}) .*S\' outside N\' (\d+) <= (\d+) \(both\)', ln)
        if not m: continue
        s = tuple(int(x) for x in m.group(1).split(',')); y = tuple(int(c) for c in m.group(2)); z = tuple(int(c) for c in m.group(3)); S = int(m.group(4)); B = int(m.group(5))
        a = tuple(st - zt for st, zt in zip(s, z)); a2 = tuple(st - yt for st, yt in zip(s, y))
        b, kind = ar.sbound(s, y, z); assert kind == 'both' and b == B
        b0 = b - ar.extra2(a, a2)
        assert S <= b0, ln[:120]
        n3 += 1; eq += (S == b0)
print('(3) %d multisets of the runs (b), (e) with both unions heavy: S\' outside N\'(B) at most the bound without the term 2 in each; equal to it in %d' % (n3, eq))
print('after2.py: every assertion passed')

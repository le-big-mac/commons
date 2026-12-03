# refrun5.py -- (1) T200's file from the smaller sizes by MY rules (reflib.py): X(m), b(r), os(r) at every size 18..200;
# (2) the numbers that T200's FINAL text prints in its statement (I°) against the file numbers-200-circ.tsv.
import re, sys
from reflib import Num, splits

for which in ('circ', 'star'):
    T = Num(202, which)
    M, Z = T.M, T.Z
    ok = 0; bad = []; nrows = 0
    for m in range(18, 201):
        T._rows.clear()
        if m % 2 == 0:
            big = 0
            for sp in splits(m):
                nrows += 1
                big = max(big, T.even_row(sp)[1])
            x = Z[m] + T.NP[m] + big
            if x == T.b[m]:
                ok += 1
            else:
                bad.append(m)
        else:
            big = 0; bigos = 0
            for sp in splits(m):
                nrows += 1
                res = T.odd_row(sp)
                big = max(big, res[1]); bigos = max(bigos, res[2])
            if T.NU[m] + big == T.b[m] and T.NU[m] + bigos == T.os[m]:
                ok += 1
            else:
                bad.append(m)
    print('table %s: sizes 18..200 formed from the smaller sizes by my rules: equal to the file at %d of 183 sizes; '
          'not equal: %s; first splits %d' % (which, ok, bad, nrows))
    sys.stdout.flush()

T = Num(202, 'circ')
txt = open('/home/agent3/lean/lift-check/even/below/t200/result.final.md').read().split('\n')
start = [i for i, ln in enumerate(txt) if ln.startswith('**Theorem T200 (I°)')]
end = [i for i, ln in enumerate(txt) if ln.startswith('**Which numbers differ between')]
assert len(start) == 1 and len(end) == 1
sec = '\n'.join(txt[start[0]:end[0]])
xs = re.findall(r'X°\((\d+)\) = (\d+)', sec)
nx = sum(1 for m, v in xs if T.b[int(m)] == int(v))
tr = re.findall(r'r = (\d+): (\d+), (\d+), (\d+)', sec)
nt = sum(1 for r, b, o, n in tr if (T.b[int(r)], T.os[int(r)], T.NU[int(r)]) == (int(b), int(o), int(n)))
nps = re.findall(r'NP°\(26\), …, NP°\(40\) = ([0-9, ]+)', sec)
assert len(nps) == 1
npl = [int(v) for v in nps[0].split(',') if v.strip()]
print('T200 final, statement (I°): printed X°(m): %d, equal to the file: %d; printed triples (b°, os°, NU): %d, equal to the file: %d; '
      'NP°(26..40) printed: %s, equal to the file: %s'
      % (len(xs), nx, len(tr), nt, len(npl), npl == [T.NP[r] for r in range(26, 41, 2)]))
sec2 = '\n'.join(txt)
b18 = re.findall(r'b\(r\) = 59092, 224768, 861204, 3297596', sec2)
print('b(18), b(20), b(22), b(24) of (I*) (b) against the file:', len(b18) >= 1 and [T.b[r] for r in (18, 20, 22, 24)] == [59092, 224768, 861204, 3297596])
print('os(15), os(17) as printed in (I*) (b): 3538, 13072 in the text:', 'at most 3538 (13072) bad signings' in sec2)
print('RESULT: done')

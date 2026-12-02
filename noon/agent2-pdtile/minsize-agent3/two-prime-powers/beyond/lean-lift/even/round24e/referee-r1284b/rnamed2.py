# rnamed2.py -- the pairs of the author's named2.out and forms-named.out (read as data: modulus, X, Y and the number printed there),
# counted again from the definition by rpairs.analyse; each |Pi| is held against the number on the author's line.
import re, sys, time, ast
import rcount, rpairs
D = '/home/agent3/lean/lift-check/even/round24e/r1284/'
t0 = time.time(); nd = 0; n = 0
seen = set()
for fn in ('named2.out', 'forms-named.out'):
    for line in open(D + fn).read().splitlines():
        m = re.search(r'^(\(\w+\)|[^:]*?)\s*:?\s*Z_(\d+)[^X]*X = (\[[^\]]*\]), Y = (\[[^\]]*\]): \|Pi\| = (\d+)', line)
        if not m:
            continue
        tag = line.split(' Z_')[0][:40]
        mod = int(m.group(2)); X = ast.literal_eval(m.group(3)); Y = ast.literal_eval(m.group(4)); want = int(m.group(5))
        key = (mod, tuple(sorted(X)), tuple(sorted(Y)))
        R = rpairs.analyse(mod, X, Y)
        cx = rpairs.classes(mod, X, R['jX']) if R['jX'] else [list(range(12))]
        cy = rpairs.classes(mod, Y, R['jY']) if R['jY'] else [list(range(8))]
        ok = R['Pi'] == want
        nd += not ok; n += 1
        print("%s %s: Z_%d: |Pi| = %d = %d + %d + %d (A, B1, B2); the author's line has %d: %s; |N'(X)| = %d, |O(Y)| = %d, |W(Y)| = %d; j_X = %s %s, j_Y = %s %s%s"
              % (fn, tag, mod, R['Pi'], R['A'], R['B1'], R['B2'], want, 'EQUAL' if ok else 'DIFFERS', R['NpX'], R['OY'], R['W'], R['jX'],
                 tuple(len(c) for c in cx), R['jY'], tuple(len(c) for c in cy), '' if key not in seen else ' (a pair counted above)'), flush=True)
        seen.add(key)
print("lines: %d, distinct pairs: %d, differing: %d  [%d s]" % (n, len(seen), nd, time.time() - t0))

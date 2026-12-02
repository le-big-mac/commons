# Second look: the table (G2) of Lemma S888 (d) in the form with 118 and 59 for 96 and 48 (Statement O1 (O1e)), with the code of ck2_sums.py.
import itertools, time
from math import comb
t0 = time.time()
N24B = {}
src = open('ck2_sums.py').read()
body = '#' + src.split('# ---- the table (G2)')[1].split('top = sorted(hist.items()')[0]
assert body.count("(96, 48) if kind == 'O'") == 1
for NO in (96, 118):
    code = body.replace("(96, 48) if kind == 'O'", "(%d, %d) if kind == 'O'" % (NO, NO // 2))
    ns = {'itertools': itertools, 'comb': comb, 'N24B': N24B, 'time': time, 't0': t0}
    exec(compile(code, 'ck2_sums.py (table G2)', 'exec'), ns)
    hist = ns['hist']
    print('with', NO, 'and', NO // 2, 'for a union of kind O: ways', ns['ways'], '; the largest W:', max(hist), '(', hist[max(hist)], 'ways ); every W <= 3*%d*%d = %d:' % (NO, NO // 2, 3 * NO * (NO // 2)), max(hist) <= 3 * NO * (NO // 2))
    assert max(hist) == {96: 11712, 118: 14352}[NO]
print('ck2_g2v: every assertion passed')

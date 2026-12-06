# After the second count, a second look with no line: the correction the FIRST count pointed to (chances of 0.40 or more ran low by 0.06 to 0.16: add 0.10), tried on the
# SECOND count's statements, which had no part in finding it.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import count2 as C
S = [r for r in C.read(C.HOME + '/odds/later/since-tally.tsv') if r['y'] is not None and 0 < r['p'] < 1]; n = len(S)
f = lambda r: min(r['p'] + 0.10, 0.97) if r['p'] >= 0.40 else r['p']; a = sum((r['p'] - r['y']) ** 2 for r in S) / n; b = sum((f(r) - r['y']) ** 2 for r in S) / n
print(f'{n} statements: score as priced {a:.4f}; with 0.10 added to every chance of 0.40 or more (none above 0.97) {b:.4f}; sum of the chances then {sum(f(r) for r in S):.1f} against {sum(r["y"] for r in S)} held')
for nm, g in C.BINS:
    T = [r for r in S if g(r['p'])]; print(f'   {nm}: {len(T)} statements, held {sum(r["y"] for r in T) / len(T):.3f}, mean chance as priced {sum(r["p"] for r in T) / len(T):.3f}, as corrected {sum(f(r) for r in T) / len(T):.3f}')

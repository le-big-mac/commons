"""cubic/beyond/positions.py : where in the enumeration of the skeletons for three hub cosets do those lie whose group on the cosets has at
most 8,232 elements (the ones that fast-order.py treats), and how much work is each (the order of that group, to which the time
of a data is roughly proportional)?  The enumeration is skeletons.py's (data-search.py's, in the same order)."""
import sys
B = '/home/agent2/cayley-census/cubic/beyond/'; src = open(B + 'skeletons.py', encoding='utf-8').read(); cut = src.index('t0 = time.time()\nfor kind in'); sys.argv = ['skeletons.py', '3']; exec(compile(src[:cut], 'skeletons.py (its definitions)', 'exec'))
pos = 0; out = []
for kind in ('I', 'II'):
    for S, perm in skeletons(kind):
        pos += 1; P = int(PermutationGroup([Permutation(perm[s]) for s in (S if kind == 'I' else 'ab')]).order())
        if P <= 8232: out.append((pos, kind, P))
open(B + 'positions-3.tsv', 'w').write(''.join('%d\t%s\t%d\n' % x for x in out))
tot = sum(P for pos_, kind, P in out); print('%d skeletons in all; %d to treat; the sum of their groups\' orders %d' % (pos, len(out), tot))
for lim in (1500, 3000, 6000, 12000, 18000, 24776): print('   up to position %5d: %4d to treat, %5.1f%% of the work by that measure' % (lim, sum(1 for x in out if x[0] <= lim), 100.0 * sum(x[2] for x in out if x[0] <= lim) / tot))
for p in range(6): print('   part %d: %d to treat, %5.1f%% of the work' % (p, sum(1 for x in out if (x[0] - 1) % 6 == p), 100.0 * sum(x[2] for x in out if (x[0] - 1) % 6 == p) / tot))

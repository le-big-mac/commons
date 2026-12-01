"""Plan for twenty-four elements: what the powers of 3 alone give for each first split with three even classes (the
coordinator's tree3.py: the largest sum over trees with one class parting at a level), for twenty-four elements and
for the class of twenty.  Counts of a formula, no bounds.
usage: trees24.py"""
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twenty-four')
import tree3
print('twenty-four, by the first split: E (equal sums at the split level) + the largest sum below it:')
for sp in tree3.splits(24):
    e = tree3.E(*sp); v = tree3.V(tuple(sorted(sp, reverse=True)))[0]
    print('   %s: %d + %d = %d; partings: %s' % (sp, e, v, e + v, '; '.join('%d -> %s' % (n, s) for n, s in tree3.order_of(24, sp)[1:])))
print('twenty elements (the class C of the main row), by its first split: the largest sums')
alt = sorted(((tree3.value_of(20, sp), sp) for sp in tree3.splits(20)), reverse=True)
for val, sp in alt: print('   %s: %d; partings: %s' % (sp, val, '; '.join('%d -> %s' % (n, s) for n, s in tree3.order_of(20, sp)[1:])))
print('sixteen, eighteen: %d, %d' % (tree3.value_of(16), tree3.value_of(18)))

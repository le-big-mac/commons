"""Further task (twenty-six to thirty-two elements): the structure of section 42's multisets (final24.json): the tree of
classes modulo the powers of 3, the classes modulo 5 and 25, 7, 11, 13, and how the classes modulo 5 sit in the tree.
usage: look26.py"""
import json
J = json.load(open('/home/agent3/lean/lift-check/even/twenty-four/final24.json'))
def v3path(p, n):
    out = []; k = 1
    while n % 3 ** k == 0: out.append(p % 3 ** k); k += 1
    return out
for m in (26, 28, 30, 32):
    E = J[str(m)]; n = E['n']; P = E['pairs']
    print('m = %d, n = %d = %s, count %d; first: %s' % (m, n, E['n_factored'], E['count'], E['first']))
    print('   classes: %s' % {k: v for k, v in E['classes'].items()})
    K = 1
    while n % 3 ** (K + 1) == 0: K += 1
    # the tree: for each level, the classes (sizes) and for each pair its chain of class sizes
    def size_chain(p):
        ch = []
        for k in range(1, K + 1):
            ch.append(2 * sum(1 for q in P if q % 3 ** k == p % 3 ** k))
        return ch
    print('   pair: residue mod 5, mod 25 | mod 7, 11, 13 | sizes of its classes modulo 3, 9, 27, ...')
    for p in sorted(P, key=lambda p: (size_chain(p), [p % 3 ** k for k in range(1, K + 1)])):
        print('   %9d: %d %2d | %d %2d %2d | %s  (mod 9: %d, mod 27: %d, mod 81: %d)' % (p, p % 5, p % 25, p % 7, p % 11, p % 13 if n % 13 == 0 else -1, size_chain(p), p % 9, p % 27, p % 81))

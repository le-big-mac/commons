"""agent3, 29 November 2026.  The seventeen-element multiset of count4.py on Z_(4L), L = 255255, counted a second way,
by integer slices (twelve/mine/even_lift13.py's criterion), with the three kinds of divisor taken apart:
 d | L:   the signed weights on the residues modulo the primes of d vanish (the slice criterion);
 d = 2e:  the same for the signing twisted by the parity of the elements;
 d = 4e:  i^b is 1, i, -1, -i for b = 0, 1, 2, 3 modulo 4, and 1 and i are independent over the field of the e-th roots
          of unity (e odd), so the sum vanishes at the primitive 4e-th roots exactly if, with every element b that is
          2 or 3 modulo 4 taking the opposite sign, the even elements vanish at e and the odd elements vanish at e.
All signings; every divisor e of L in each kind.  usage: count4_slices.py"""
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twelve/mine')
from itertools import product
from even_lift13 import vanishes, primes_of
from count4 import build
z, T13 = 0, (5, 7, 8, 9, 10); chi, tau = '+++++-+++++-+++++', '-++++++-+++++++++'
B, L = build(z, T13, chi, tau); m = len(B)
P = primes_of(L); subsets = [tuple(p for p, u in zip(P, bits) if u) for bits in product((0, 1), repeat=len(P))]
res = {S: [tuple(b % p for p in S) for b in B] for S in subsets}
par = [b % 2 for b in B]; hi = [1 if b % 4 >= 2 else 0 for b in B]
def weights(signs, S, keep=None):
    w = {}
    for i, (e, k) in enumerate(zip(signs, res[S])):
        if keep is None or par[i] == keep: w[k] = w.get(k, 0) + e
    return w
t0 = time.time(); n0 = n1 = n2 = tot = 0
for eps in product((1, -1), repeat=m):
    tw1 = tuple(-e if p else e for e, p in zip(eps, par)); tw2 = tuple(-e if h else e for e, h in zip(eps, hi))
    a = any(vanishes(weights(eps, S), list(S)) for S in subsets)
    b = any(vanishes(weights(tw1, S), list(S)) for S in subsets)
    c = any(vanishes(weights(tw2, S, 0), list(S)) and vanishes(weights(tw2, S, 1), list(S)) for S in subsets)
    n0 += a; n1 += b; n2 += c; tot += (a or b or c)
print('%s on Z_%d' % (sorted(B), 4 * L))
print('bad at a divisor of L: %d; bad at a divisor 2e: %d; bad at a divisor 4e: %d; bad at some divisor of 4L: %d of %d (twice 17394 is %d); %.0f s' % (n0, n1, n2, tot, 2 ** m, 2 * 17394, time.time() - t0))

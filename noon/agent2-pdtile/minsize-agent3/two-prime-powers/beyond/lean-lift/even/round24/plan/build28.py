"""Further task: twenty-eight elements, one variant of section 42's multiset, all pairs, counted exactly
(exactmulti.count_multi).  The class of twelve modulo 5 is moved INTO the class of twenty: its class of four modulo 25
is one pair of each class of six of the twenty, its four classes of two are the four pairs of the class of eight; the
two pairs of the second level are a class of four modulo 5 of their own.  The shapes say (written before the run):
the 1728 signings first bad at 225 go, 2*6*6*4*4 = 1152 first bad at 675 come: 47522082 - 576 = 47521506.
usage: build28.py record|lev3"""
import sys, json, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twenty-four')
import exactmulti
from full24 import crt
J = json.load(open('/home/agent3/lean/lift-check/even/twenty-four/final24.json'))
E = J['28']; n = E['n']; P = E['pairs']; assert n == 729 * 25 * 7 * 11 * 13
which = sys.argv[1]
r25 = {p: p % 25 for p in P}
if which == 'lev3':
    r25.update({16538121: 2, 6597504: 7, 10904382: 12, 11336679: 17,       # the four pairs of the class of eight
                7619517: 22, 9500346: 22,                                    # one pair of each class of six: the class of four modulo 25
                14713497: 0, 17579277: 0, 1892745: 1, 3484395: 1,            # the other pairs of the sixes: two classes of four modulo 5
                15962187: 4, 10343787: 4,                                    # the two pairs of the second level
                14527513: 3, 13000988: 3})                                   # P u P'
items = [(crt([p % 729, r25[p], p % 7, p % 11, p % 13], [729, 25, 7, 11, 13]), 2) for p in P]
els = [b for b, mu in items for _ in range(mu)]
t0 = time.time(); tot, first = exactmulti.count_multi(items, n)
cl = lambda q: sorted((sum(1 for x in els if x % q == c) for c in set(x % q for x in els)), reverse=True)
print('%s: Z_%d, pairs at %s' % (which, n, sorted(b for b, mu in items)))
print('   classes modulo 5: %s; modulo 25: %s' % (cl(5), cl(25)))
print('   %d bad signings of 2^28 (exact), %+d against section 42\'s %d; first bad at: %s; %d s' % (tot, tot - E['count'], E['count'], ', '.join('%d: %d' % kv for kv in sorted(first.items())), time.time() - t0), flush=True)

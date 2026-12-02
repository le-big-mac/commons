"""agent3, 1 December 2026.  One computation after Z20's report: the planner's multiset of twenty-four elements on
Z_467775, with the residues modulo 7 of its class of twenty replaced by those of Z20's Fact 8 (a) (the class of eight
as four pairs of classes modulo 7, each class of six as the three other classes in pairs), and the two small pairs P,
P' placed in every pair of classes modulo 7.  Each of the 49 multisets is counted by fastmulti2 (a test modulo a prime);
the largest are recounted exactly by exactmulti, with the count by the least bad divisor.   usage: try_seven24.py"""
import json, sys, os, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'twenty-four'))
from fastmulti2 import Counter
from exactmulti import count_multi
N = 467775; B = json.load(open('../twenty-four/final43.json'))['24']['elements']; assert len(B) == 24
A = [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]
def d3(b, k, skip=0): return tuple((b // 3 ** i) % 3 for i in range(skip, skip + k))
c3 = collections.Counter(b % 3 for b in B); big = max(c3, key=c3.get)
C = sorted((b for b in B if b % 3 == big), key=lambda b: (d3(b, 4, 1), b % 25)); rest = sorted(b for b in B if b % 3 != big)
As = sorted(A, key=lambda b: (d3(b, 4), b % 25))
for x, y in zip(C, As): assert d3(x, 4, 1) == d3(y, 4) and x % 25 == y % 25, (x, y)       # the two classes of twenty are the same in the tree of 3 and modulo 25
P = [b for b in rest if b % 3 == rest[0] % 3]; Pp = [b for b in rest if b % 3 != rest[0] % 3]; assert len(P) == 2 and len(Pp) == 2
idem7 = (N // 7) * pow(N // 7, -1, 7) % N
def with7(b, r): return (b + (r - b % 7) * idem7) % N
Cn = [with7(x, y % 7) for x, y in zip(C, As)]
cnt = Counter(N); out = []
print('the class of twenty with the new residues modulo 7: classes', sorted(collections.Counter(b % 7 for b in Cn).values(), reverse=True), flush=True)
print('the planner\'s multiset as it is:', cnt.count(B), flush=True)
for rp in range(7):
    for rq in range(7):
        M = Cn + [with7(b, rp) for b in P] + [with7(b, rq) for b in Pp]; c = cnt.count(M); out.append((c, rp, rq, M))
out.sort(reverse=True)
for c, rp, rq, M in out[:8]: print('P at %d, P\' at %d modulo 7: %d (classes at 7: %s)' % (rp, rq, c, sorted(collections.Counter(b % 7 for b in M).values(), reverse=True)), flush=True)
print('the least of the 49:', out[-1][0])
c, rp, rq, M = out[0]
ex = count_multi(sorted(collections.Counter(M).items()), N); ex = ex[0] if isinstance(ex, tuple) else ex
tot, first = cnt.count(M, by_divisor=True)
print('BEST: P at %d, P\' at %d: fast %d, EXACT %d (%s); against 3206110: %+d' % (rp, rq, c, ex, 'EQUAL' if ex == c else 'DIFFERENT', ex - 3206110))
print('elements:', sorted(M)); print('by the least bad divisor (fast count):', ', '.join('%d: %d' % kv for kv in sorted(first.items())))

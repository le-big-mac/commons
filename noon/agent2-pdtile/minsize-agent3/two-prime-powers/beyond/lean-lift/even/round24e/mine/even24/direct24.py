"""agent3, 2 December 2026.  Direct exact count, on Z_935550 = 2·467775, of the record of twenty-four elements with ONE
element made odd and the others even (the first set P of twice24.py: the element number 0), by the reader's exact
counter, every divisor of 935550.  The multiset is cut from the common brief of round24b (not typed).
usage: direct24.py"""
import sys, re
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
from exactn import count, divisors
N = 467775; N2 = 2 * N; assert N2 == 935550 == 2 * 3**5 * 5**2 * 7 * 11
brief = open('/home/agent3/lean/lift-check/even/round24b/brief-twenty-four-b-COMMON.md', encoding='utf-8').read()
mm = re.search(r'for the multiset \[([0-9, ]+)\] \(section 43', brief); assert mm
B = [int(x) for x in mm.group(1).split(',')]; assert len(B) == 24 and B == sorted(B)
P = {0}
L = sorted((b if ((b % 2 == 1) == (i in P)) else b + N) for i, b in enumerate(B))
assert sorted(x % N for x in L) == B and sum(x % 2 for x in L) == 1 and all(0 <= x < N2 for x in L)
print('the lifted multiset on Z_%d:' % N2, L)
total, first, bad = count(L, N2)[:3]
print('on Z_%d (%d divisors): %d bad signings of %d; twice 3206110 is %d' % (N2, len(divisors(N2)), total, 1 << 24, 2 * 3206110))
print('odd elements:', sum(x % 2 for x in L), '; first bad at (divisor: number):', {int(d): int(c) for d, c in sorted(first.items())})

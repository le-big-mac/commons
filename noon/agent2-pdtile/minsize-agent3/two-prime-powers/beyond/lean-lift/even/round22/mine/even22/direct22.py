"""agent3, 1 December 2026.  Direct exact count, on Z_187110 = 2·93555, of the record of twenty-two elements with ONE element
of one pair moved by 93555 (the first set P of twice22.py), by the reader's exact counter, every divisor of 187110.
usage: direct22.py"""
import sys
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
from exactn import count, divisors
N2 = 187110
B = [38207, 44540, 44540, 65930, 65930, 67814, 67814, 82098, 82098, 113038, 113038, 131762, 153956, 153956, 164486, 164486, 167360, 167360, 185534, 185534, 186602, 186602]
assert len(B) == 22 and sorted(b % 93555 for b in B) == sorted(2 * [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047])
total, first, bad = count(B, N2)[:3]
print('on Z_%d (%d divisors): %d bad signings of %d; twice 836930 is %d' % (N2, len(divisors(N2)), total, 1 << 22, 2 * 836930))
print('odd elements:', sum(b % 2 for b in B), '; first bad at (divisor: number):', {int(d): int(c) for d, c in sorted(first.items())} if isinstance(first, dict) else first)

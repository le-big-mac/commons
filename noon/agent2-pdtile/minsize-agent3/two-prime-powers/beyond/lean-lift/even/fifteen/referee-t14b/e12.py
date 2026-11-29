r"""Referee: where the class of four modulo 5 inside the class of ten lies, in E1 and in E2; the count of E2 reduced modulo 135."""
from collections import Counter
import rlib
for name, B, n in (('E1', [19, 28, 51, 56, 112, 115, 118], 135), ('E2', [97, 127, 298, 469, 481, 500, 870], 945)):
    c3 = Counter(b % 3 for b in B); big = max(c3, key=c3.get); C = [b for b in B if b % 3 == big]
    c9 = Counter(b % 9 for b in C); k = max(c9, key=c9.get); K = [b for b in C if b % 9 == k]
    c5 = Counter(b % 5 for b in B); fours = [[b for b in B if b % 5 == r] for r in c5 if c5[r] == 2]
    print(name, 'pairs:', B, '; in the class of ten:', C, '; in its class of six:', K, '; the classes of four modulo 5 (as pairs):', fours,
          '; the one inside the ten has', [sum(1 for b in f if b in K) for f in fours if all(b in C for b in f)], 'of its two pairs in the class of six')
R = sorted(b % 135 for b in [97, 127, 298, 469, 481, 500, 870] for _ in (0, 1))
print('E2 reduced modulo 135:', R, 'has', rlib.count(R, 135), 'bad signings on Z_135')

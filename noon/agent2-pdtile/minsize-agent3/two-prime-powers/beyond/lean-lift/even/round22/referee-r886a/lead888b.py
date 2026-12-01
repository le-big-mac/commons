# Referee's own: three classes of eight at three different levels, counted from the definition (a lead for (8,8,8))
import itertools
from reftrip import profile, triple_count
res = {}
for n, mult in [(27, 1), (81, 1), (135, 5)]:
    for a in itertools.product(range(1, 4), repeat=3):
        ps = [profile([(mult * x * 3 ** (lv - 1)) % n for x in [0, 0, 0, 0, 1, 1, 2, 2]], n) for lv in a]
        r = tuple(sorted(set(a)).index(x) for x in a)
        res.setdefault(tuple(sorted(r)), set()).add(triple_count(*ps))
for k in sorted(res):
    print("three classes of eight (4,2,2), levels with the sorted ranks", k, ": counts", sorted(res[k]))
assert res[(0, 1, 2)] == {57248}
print("asserted: 57248 = 8*70*70 + 8*24*70 + 8*24*24 for three different levels, on Z_27, Z_81, Z_135")

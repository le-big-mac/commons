# Referee's item E1: the numbers of Tool 1 for fifteen, twelve and seven elements that its proof uses.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import rtab
from rtab import structures5, tool1, parts, Z

S15 = structures5(15)
t15 = sorted([(tool1(list(k[0]), k[1], nonzero=False), k) for k in S15], reverse=True)
print('fifteen, one level of 5, all signings bad at 5^k (Tool 1), from the top:', t15[:4])
assert t15[0] == (924, (((11, 1, 1, 1, 1),), 0)) and t15[1][0] == 756
S12 = structures5(12)
t12 = sorted([(tool1(list(k[0]), k[1], nonzero=False), k) for k in S12], reverse=True)
print('twelve, one level of 5 with a full group, sum 0 included, from the top:', t12[:4])
assert t12[0][0] == 104
best = 0
for k in range(2, 7):
    for s in parts(12, k):
        if all(x % 2 == 0 for x in s):
            p = 1
            for x in s:
                p *= Z(x)
            best = max(best, p)
print('twelve, no full group, at least two classes (even sizes, sums 0): at most', best)
assert best == 504
S7 = structures5(7)
t7 = sorted([(tool1(list(k[0]), k[1], nonzero=False), k) for k in S7], reverse=True)
print('seven, one level of 5 with a full group:', t7)
print('3 * 846 =', 3 * 846, '< 2541 <=', 3 * 847, '; 3552 + 2540 + 432 =', 3552 + 2540 + 432, '; 2772 + 2540 + 432 =', 2772 + 2540 + 432,
      '; 3432 + 432 =', 3432 + 432)

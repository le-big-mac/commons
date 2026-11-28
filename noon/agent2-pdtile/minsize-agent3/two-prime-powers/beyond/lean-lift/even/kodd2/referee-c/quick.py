import random
from collections import defaultdict
from test_c2 import *
st = defaultdict(int)
# hand-made: b1, b2 doubling as singles
print(check([1, 2, 3, 9], 15, st))
# Z_165: joint singles
D = [crt([1, 1, 1], [3, 5, 11]), crt([2, 2, 2], [3, 5, 11]), crt([0, 3, 3], [3, 5, 11]), crt([0, 4, 4], [3, 5, 11])] + [crt([0, 0, t], [3, 5, 11]) for t in range(5, 11)]
print(D, check(D, 165, st), U([5, 11]))
rng = random.Random(1)
for _ in range(5):
    D = gen_joint(rng, 105, 14); print(105, D, check(D, 105, st))
    D = gen_random(rng, 105, 12); print(105, D, check(D, 105, st))
print(dict(st))

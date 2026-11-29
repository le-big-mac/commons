import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n1b')
from core import *
def count(B, n):
    E = sg(len(B)); bm = mod(n).badmat(B, E); return 2 * int(bm.any(axis=1).sum())
print('brief examples:', count([0,0,0,1,2,3,39,75,90],105), count([2,9,15,18,20,21,22,31,33,39],45), count([0,1,2,3,315,390,525,735,774,930,945],1155))
rng = random.Random(5); ok = 0; t = time.time()
for n, m in [(9,5),(15,6),(45,7),(21,6),(105,7),(75,6),(63,7),(35,7),(315,8),(225,7)]:
    for _ in range(6):
        B = gen_tree(n, m, rng)[0] if rng.random() < .7 else [rng.randrange(n) for _ in range(m)]
        a = count(B, n); b = bad_count_slow(B, n); assert a == b, (B, n, a, b); ok += 1
print('fast count == slow integer count on', ok, 'multisets', round(time.time()-t,1), 's')
for n in (45, 315, 1575, 4725):
    t = time.time(); M = mod(n); t1 = time.time() - t; E = sg(10); t = time.time()
    for _ in range(200): M.badmat(gen_tree(n, 10, rng)[0], E)
    print(n, 'setup', round(t1, 2), 's; per multiset', round((time.time() - t) / 200 * 1000, 3), 'ms')

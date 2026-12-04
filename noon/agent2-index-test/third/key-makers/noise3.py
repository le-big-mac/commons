"""noise3.py (PRIVATE: it knows how many items the key has) -- how often the sheet's lines 1 to 5 would hold by chance: many made-up
sets of forty readers in which no arm differs (and in which the rules file adds a quarter to each item's chance), scored as score3.py scores."""
import random, statistics, sys
sys.path.insert(0, '/home/agent2/indextest3-key'); import key3
K = len(key3.ITEMS)
def run(seed, lift_fa, lift_fc):
    rnd = random.Random(seed); base = [rnd.choice([0.02, 0.05, 0.15, 0.3, 0.5, 0.8]) for _ in range(K)]; M = {}
    for arm, lift in (('NC', 0), ('FA', lift_fa), ('FB', 0), ('FC', lift_fc)):
        h = [sum(rnd.random() < min(1, b + lift) for b in base) for _ in range(10)]; M[arm] = (statistics.mean(h), statistics.stdev(h))
    d = lambda a, b: M[a][0] - M[b][0]; e = lambda a, b: 2 * (M[a][1] ** 2 / 10 + M[b][1] ** 2 / 10) ** 0.5
    return [d('FA', 'NC') >= 1.0, d('FA', 'NC') > e('FA', 'NC'), abs(d('FB', 'NC')) <= 1.0, d('FA', 'FB') >= 1.0, (d('FC', 'NC') >= 0.5 * d('FA', 'NC')) if d('FA', 'NC') >= 1.0 else None]
for name, lf, lc in (('no arm differs', 0, 0), ('the rules file adds 0.10 to each item\'s chance', 0.10, 0.05), ('adds 0.25', 0.25, 0.12)):
    R = [run(s, lf, lc) for s in range(2000)]
    print('%-48s lines hold in: 1: %2.0f%%  2: %2.0f%%  3: %2.0f%%  4: %2.0f%%  5: %2.0f%% of the %d where it is not void' % (name, *[100 * sum(1 for r in R if r[i]) / len(R) for i in range(4)], 100 * sum(1 for r in R if r[4]) / max(1, sum(1 for r in R if r[4] is not None)), sum(1 for r in R if r[4] is not None)))

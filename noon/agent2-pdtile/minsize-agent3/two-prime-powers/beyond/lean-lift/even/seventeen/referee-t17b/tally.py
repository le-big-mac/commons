# Regenerates the multisets of a finished run of main17.py (same seed, same number) WITHOUT counting, and tallies
# the moduli, the levels and where u_1, u_2 lie against T_13, T_11, T_7.  usage: tally.py family seed number
import sys, random
from collections import Counter
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t17b')
import main17 as M
from rcount import factor

fam, seed, num = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed)
mods = Counter(); deep = Counter(); posn = Counter()
for _ in range(num):
    if fam == 'fam':
        B, n, kind = M.gen_thm2(rng, 'fam')
    elif fam == 'cor5':
        B, n, kind = M.gen_thm2(rng, 'cor5')
    elif fam == 'near':
        B, n, kind = M.gen_near(rng)
    else:
        B, n, kind = M.gen_target(rng)
    f = factor(n)
    mods[n] += 1
    deep[tuple(p for p in sorted(f) if f[p] > 1)] += 1
    j0, cls = M.split3(B, f.get(3, 0))
    if tuple(len(c) for c in cls) != (15, 1, 1):
        posn['3-split other than (15,1,1)'] += 1
        continue
    u = (cls[1][0], cls[2][0])
    idx = list(range(17))
    def where(p, sizes):
        st = M.find_struct(B, idx, p, f.get(p, 0), sizes)
        if not st:
            return 'no'
        return str(sum(1 for x in u if x in st[1][0]))
    posn[('u in T_13: ' + where(13, (5,) + (1,) * 12), 'in T_11: ' + where(11, (7,) + (1,) * 10), 'in T_7: ' + where(7, (11,) + (1,) * 6))] += 1
print('%s seed %d, the first %d multisets' % (fam, seed, num))
print('different moduli:', len(mods), ' on Z_255255:', mods[255255])
print('primes laid at level 2 (or with a third level), and how often:', sorted(deep.items(), key=lambda kv: -kv[1])[:12], ' patterns:', len(deep))
for k, v in sorted(posn.items(), key=str):
    print('  ', k, v)

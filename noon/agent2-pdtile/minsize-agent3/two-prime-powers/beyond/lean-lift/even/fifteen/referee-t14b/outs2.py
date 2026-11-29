r"""Referee, second look: the author's search outputs srch-*.out and srch2-*.out: the largest whole count named on each
modulus (lines "record N on Z_n", "Z_n N: k runs", "Z_n: N"), for the sentence of part 3 on moduli that 945 does not divide."""
import re, glob
from collections import defaultdict
D = '/home/agent3/lean/lift-check/even/fifteen/t14/'
best = defaultdict(int); files = sorted(glob.glob(D + 'srch-*.out') + glob.glob(D + 'srch2-*.out'))
for f in files:
    for line in open(f, encoding='utf-8', errors='replace'):
        for a, b in re.findall(r'\b(\d{4}) on Z_(\d+)', line): best[int(b)] = max(best[int(b)], int(a))
        for b, a in re.findall(r'Z_(\d+) (\d{4}): \d+ runs', line): best[int(b)] = max(best[int(b)], int(a))
        for b, a in re.findall(r'Z_(\d+): (\d{4})\b', line): best[int(b)] = max(best[int(b)], int(a))
print('files read:', len(files), [f.split('/')[-1] for f in files])
no = sorted(n for n in best if n % 945); yes = sorted(n for n in best if n % 945 == 0)
print('moduli that 945 does not divide: %s' % ', '.join('Z_%d %d' % (n, best[n]) for n in no))
print('   largest there: %d' % max(best[n] for n in no))
print('moduli that 945 divides: %s' % ', '.join('Z_%d %d' % (n, best[n]) for n in yes))

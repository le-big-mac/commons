"""counts for the report, from the lines of the outputs (one line for each multiset of twenty-four elements)."""
import glob, re

files = sorted(glob.glob('t2-*.out') + glob.glob('t5-*.out') + glob.glob('t3-*.out') + glob.glob('t7-*.out'))
by = {}
tot = 0
frame_only = 0
perfile = {}
for f in files:
    for ln in open(f):
        if ' total=' not in ln or ' T=335920' not in ln:
            continue
        tot += 1
        perfile[f] = perfile.get(f, 0) + 1
        g = lambda k: (int(re.search(r'\b%s=(\d+)' % k, ln).group(1)) if re.search(r'\b%s=(\d+)' % k, ln) else 0)
        m = re.search(r"placement=([a-z0-9']+)", ln)
        if not m:
            frame_only += 1
            pl = '(not of the list: the frame only)'
        else:
            pl = m.group(1)
        b = by.setdefault(pl, dict(n=0, S=0, tw=0, ntw=0, S1=0, S5=0, NmA=0, out=0, j2=0, i2=0, W=0))
        b['n'] += 1
        b['S'] = max(b['S'], g('S')); b['tw'] = max(b['tw'], g('twiceA'), g('twiceAp')); b['ntw'] += int(g('twiceA') > 0 or g('twiceAp') > 0)
        b['S1'] = max(b['S1'], g('S1A'), g('S1Ap')); b['S5'] = max(b['S5'], g('S5')); b['NmA'] = max(b['NmA'], g('NminusAA'), g('NminusAAp'))
        b['out'] = max(b['out'], g('out')); b['W'] += int(g('W') > 0)
        b['j2'] += int('-j2-' in f); b['i2'] += int('-i2-' in f)
print('multisets of twenty-four elements counted (all signings, every divisor): %d, in %d output files' % (tot, len(perfile)))
for f, c in sorted(perfile.items()):
    print('   %s: %d' % (f, c))
for pl, b in sorted(by.items()):
    print("%s: multisets %d (split level 2: %d; level 2 of 5: %d; with W not empty: %d); largest |S| %d; largest |S_1| %d; largest |S_5| %d; multisets with a value of eta or eta' taken twice: %d (most values twice: %d); largest |N'(A) minus A(A)| %d; largest Bad minus F_0 %d" % (
        pl, b['n'], b['j2'], b['i2'], b['W'], b['S'], b['S1'], b['S5'], b['ntw'], b['tw'], b['NmA'], b['out']))
for f in sorted(glob.glob('*.out')):
    last = open(f).read().strip().splitlines()[-1] if open(f).read().strip() else '(empty)'
    print('LAST LINE %s: %s' % (f, last[:230]))
import os
print('error files not empty:', [f for f in sorted(glob.glob('*.err')) if os.path.getsize(f) > 0])

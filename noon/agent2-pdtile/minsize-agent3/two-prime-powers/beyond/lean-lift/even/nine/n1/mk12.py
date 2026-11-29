import re
rec = {}; tot = 0; above = 0; exact = 0; cross = []
for fn in ('twelve-rand-81.out', 'twelve-cls-82.out', 'twelve-unif-83.out'):
    txt = open(fn).read()
    for line in txt.splitlines():
        mm = re.match(r'^\s+(\([\d, ]+\))\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)$', line)
        if mm:
            r = rec.setdefault(mm.group(1).replace(', ', ',').replace(',)', ')'), [0, 0, 0, 0])
            r[0] += int(mm.group(2)); r[1] = max(r[1], int(mm.group(3))); r[2] = max(r[2], int(mm.group(4))); r[3] = max(r[3], int(mm.group(5)))
        mm = re.match(r'^  multisets\s+(\d+)$', line)
        if mm: tot += int(mm.group(1))
        mm = re.match(r'^  ABOVE 539/2048\s+(\d+)$', line)
        if mm: above += int(mm.group(1))
        mm = re.match(r'^  with exactly 539/2048\s+(\d+)$', line)
        if mm: exact += int(mm.group(1))
order = sorted(rec.items(), key=lambda kv: -kv[1][2])
best = order[0][1][2]; nmax = max(r[3] for r in rec.values())
lead = ', '.join('%s: %d' % (k, r[2]) for k, r in order[:8])
s = ("Records only, nothing claimed (`explore12.py`, outputs `twelve-*.out`; exact counts over all 4096 signings of %d\n"
     "  multisets of twelve elements on moduli from 9 to 315, tree-shaped, split-first and uniformly random): %d of them\n"
     "  were above 539/2048 and %d had exactly 539/2048; the largest numbers of bad signings beyond \"sum 0\" met, by 3-split\n"
     "  (signings of 4096; 539/2048 means 154): %s; the largest N′ met had %d signings.") % (tot, above, exact, lead, nmax)
open('twelve-lead.txt', 'w').write(s); print(s)

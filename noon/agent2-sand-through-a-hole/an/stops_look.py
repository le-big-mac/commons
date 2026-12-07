"""stops_look.py RUNS-FOLDER : a look made after sheet 3's score.  WHERE did the flow stand?
A run's stops file has a line for every time no disc passed for 15 time units (the program then takes the discs nearest the hole away and
goes on).  In a bin whose filling is kept, every such line is an arch over the hole.  In a bin left to empty, a stop while the bin is still
well filled is an arch too; a stop when the bin has nearly run out is another thing: the discs that are left stand in two heaps beside the
hole on the flat bottom, and the program digs at them until it finds nothing to take (the file's last line is that end).
Part 1, the big bins left to empty (12,000 discs, hole 10): stops while the surface was above 50 (the lowest height any rate of the
sheets is taken at), stops after that, and how many discs were in the bin when the flow first stood below that height (the heaps).
Part 2, sheet 4's bins (4,000 discs, hole 8, ended after 3,000 discs; rates taken while the surface sinks from 90 to 60): stops above 60.
Part 3, the bins whose filling is kept: stops, discs passed, and discs passed for each stop."""
import sys, glob, numpy as np
R = sys.argv[1].rstrip('/') + '/'
def runs_of(c): return [p[:-6] for p in sorted(glob.glob(R + c + '/s*.clogs')) if 'ended' in open(p[:-6] + '.log').read()]
def stops_of(p):
    C = np.loadtxt(p + '.clogs', ndmin=2); S = np.loadtxt(p + '.samples', ndmin=2); out = []
    for k in range(C.shape[0]):
        i = int(np.searchsorted(S[:, 0], C[k, 0], side='right')) - 1; out.append((float(S[max(i, 0), 2]), int(C[k, 2]), float(S[max(i, 0), 3])))
    return out          # for each line: the surface when the last disc before it passed, the discs then in the bin, the height of the highest disc
print('Part 1: big bins left to empty')
for c, what in (('A1', 'free rolling, rough walls (sheet 1)'), ('A2', 'free rolling, smooth side walls (sheet 1)'), ('A6a', 'free rolling, smooth side walls, a lid (sheet 1)'),
                ('R7', 'rolling resisted at 0.3, rough walls'), ('R7lid', 'rolling resisted at 0.3, rough walls, a lid'), ('R6', 'rolling resisted at 0.3, smooth side walls'), ('R6lid', 'rolling resisted at 0.3, smooth side walls, a lid')):
    above = below = 0; heap = []; where = []; tops = []; P = runs_of(c)
    for p in P:
        st = stops_of(p); first = None
        for k, (surf, left, top) in enumerate(st):
            last = k == len(st) - 1
            if surf > 50.0 and not last: above += 1; where.append('%d discs in the bin, surface %.0f' % (left, surf))
            else:
                if first is None: first = left; tops.append(top)
                if not last: below += 1
        heap.append(first)
    if not P: print('%-6s no runs' % c); continue
    print('%-6s %s: %d runs; stops with the surface above 50: %d%s; stops after that, before the end: %d; discs in the bin when the flow first stood below 50: mean %.0f (%d to %d); the highest disc then stood %.0f to %.0f above the bottom'
          % (c, what, len(P), above, (' (' + '; '.join(where) + ')') if where else '', below, np.mean(heap), min(heap), max(heap), min(tops), max(tops)))
print('Part 2: the bins of sheet 4')
for c in ('L-usual-free-nolid', 'L-usual-free-lid', 'L-stiff-free-nolid', 'L-stiff-free-lid', 'L-stiff-roll0.3-nolid', 'L-stiff-roll0.3-lid'):
    P = runs_of(c); per = []
    for p in P: st = stops_of(p); per.append('%d (%d of them with the surface between 90 and 60)' % (sum(1 for s, l, t in st if s > 60.0), sum(1 for s, l, t in st if 60.0 < s <= 90.0)))
    print('%-22s %d runs; stops with the surface above 60, run by run: %s' % (c, len(P), '; '.join(per)))
print('Part 3: bins whose filling is kept (every stop an arch)')
for name, sets in (('sheet 2, free rolling (hole 8)', ('S-base-low', 'S-base-high')), ('sheet 2, rolling resisted at 0.1', ('S-mur0.1-low', 'S-mur0.1-high')), ('sheet 2, rolling resisted at 0.3', ('S-mur0.3-low', 'S-mur0.3-high')),
                   ('sheet 3, R1, the filling doubled again', ('R1-high8',)), ('sheet 3, R2, hole 12, rolling resisted at 0.3', ('R2-0.3-low', 'R2-0.3-high')), ('sheet 3, R2, hole 12, free rolling', ('R2-0-low', 'R2-0-high')),
                   ('sheet 3, R3, bin 24, rolling resisted at 0.3', ('R3-0.3-low', 'R3-0.3-high')), ('sheet 3, R3, bin 24, free rolling', ('R3-0-low', 'R3-0-high')),
                   ('sheet 3, R4, bin 60, rolling resisted at 0.3', ('R4-0.3-low', 'R4-0.3-high')), ('sheet 3, R4, bin 60, free rolling', ('R4-0-low', 'R4-0-high')), ('sheet 3, R5, soft springs, rolling resisted at 0.3', ('R5-low', 'R5-high'))):
    n = st = ex = 0
    for c in sets:
        for p in runs_of(c):
            n += 1; st += sum(1 for l in open(p + '.clogs') if not l.startswith('#')); ex += int(open(p + '.log').read().split(' steps: ')[1].split()[0])
    print('%-52s %2d runs, %3d stops, %6d discs passed%s' % (name, n, st, ex, ('; one stop to %d discs' % round(ex / st)) if st else ''))

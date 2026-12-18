#!/usr/bin/env python3
"""AFTER-LOOK (after my checker's report 92; nothing sealed is touched; my replay of its figures). Each later
survey tied to Picard's toise in its own way: the survey of 1740 by its dig (0.999019, made with its own rods);
Delambre by his own side Brie-Montlhery over Picard's (13,107.2 / 13,121.5 = 0.998910), because the toises of 1740
are not Delambre's (the same line: 13,108.32 in 1740). The run tied both by the dig. And the survey of 1740 at its
two sizes: the first part's two series (reckoned on the base at Paris) and the second part's list (at the size of
the base near Amiens)."""
import os, re
H = os.path.expanduser('~/picard/third/')
run = open(H + 'out/run.out', encoding='utf-8').read(); sc = open(H + 'after/out/scale.out', encoding='utf-8').read()
m = re.search(r'mean: the first series ([\d.]+), the second series ([\d.]+) parts', sc); s1, s2 = -float(m.group(1)), -float(m.group(2))
dig = (5657 + 2 / 6 + 8 / 72) / 5663.0; side = 13107.2 / 13121.5; shiftD = (dig / side - 1) * 1e4
print('Cassini\'s dig %.6f; Delambre\'s side over Picard\'s %.6f; a line of Picard\'s held to Delambre\'s moves by %+.2f parts in 10,000 when tied by the side' % (dig, side, shiftD))
def five(label, route):
    mm = re.search(r'^\s+%s\s+%s\s+I-K\s+([-+\d.]+)\s+K-L\s+([-+\d.]+)\s+I-L\s+([-+\d.]+)\s+L-N\s+([-+\d.]+)\s+I-N\s+([-+\d.]+)' % (re.escape(label), re.escape(route)), run, re.M)
    return [float(x) for x in mm.groups()]
ROWS = [('1740, the list (the base near Amiens)', 'the survey of 1740', 0.0), ('1740, the first series (the base at Paris)', 'the survey of 1740', s1), ('1740, the second series (the base at Paris)', 'the survey of 1740', s2),
        ('Delambre, tied by his own side', 'Delambre, the mill put back', shiftD), ('Delambre, tied by the dig (as in the run)', 'Delambre, the mill put back', 0.0)]
print('\n%-46s %-22s  I-K    K-L    I-L    L-N    I-N   triangle  L-N less it' % ('yardstick', 'route'))
R = {}
for lab, key, sh in ROWS:
    for route in ('the route he chose', 'the route he rejected', 'all his angles'):
        v = [x + sh for x in five(key, route)]; t = sum(v[:3]) / 3; R[(lab, route)] = t
        print('%-46s %-22s %+5.1f  %+5.1f  %+5.1f  %+5.1f  %+5.1f   %+5.1f    %+5.1f' % ((lab, route) + tuple(v) + (t, v[3] - t)))
ch = [R[(l, 'the route he chose')] for l, _, _ in ROWS]; rj = [R[(l, 'the route he rejected')] for l, _, _ in ROWS]; al = [R[(l, 'all his angles')] for l, _, _ in ROWS]
print('\nthe triangle Clermont-mill-Coivrel, mean of its three sides: the route he chose %s; the route he rejected %s; all his angles %s' % (', '.join('%+.1f' % x for x in ch), ', '.join('%+.1f' % x for x in rj), ', '.join('%+.1f' % x for x in al)))
print('each survey tied its own way (the first four): the chosen route too long by %.1f to %.1f, the rejected too short by %.1f to %.1f' % (min(-x for x in ch[:4]), max(-x for x in ch[:4]), min(rj[:4]), max(rj[:4])))
print('with Delambre tied by the dig as well: %.1f to %.1f and %.1f to %.1f' % (min(-x for x in ch), max(-x for x in ch), min(rj), max(rj)))

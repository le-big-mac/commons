#!/usr/bin/env python3
"""AFTER-LOOK (after the sealed run of the third look; nothing sealed is touched). The book of 1744 gives some lines
three times: in its first part by the first series and by the second series (both reckoned from the base at Paris,
Brie-Montlhery 13,108.32, the base that Cassini's dig ties to Picard's), and in its second part's list of
triangles (to a fraction of a toise). How do the three differ in size, and what does the run's table of five lines
become if the survey of 1740 is taken at the size of its own first part?"""
import os, re, glob
H = os.path.expanduser('~/picard/third/')
def rows(pg):
    R = {}
    for l in open(H + 'data/c1744/%s.txt' % pg, encoding='utf-8'):
        c = [x.strip() for x in l.split('|')]
        if c[0] == 'ROW': R[re.sub(r'[^a-z]', '', c[1].lower())] = float(c[2].split()[0].replace(',', '.'))
    return R
F1, F2 = rows('f056'), rows('f062')
SECOND = {'declermontanoyers': 11432 + 2 / 3, 'denoyersasourdon': 10328.25, 'desourdonavillersbretonneux': 10029.5}
print('line                              first series   second series   second part   first less second part (parts in 10,000)   second series less second part')
d1 = []; d2 = []
for k, v in SECOND.items():
    a, b = F1.get(k), F2.get(k)
    p1 = (a / v - 1) * 1e4; p2 = (b / v - 1) * 1e4; d1.append(p1); d2.append(p2)
    print('%-32s %12.2f %14.2f %14.2f %12.1f %40.1f' % (k, a, b, v, p1, p2))
m1 = sum(d1) / len(d1); m2 = sum(d2) / len(d2)
print('mean: the first series %.1f, the second series %.1f parts in 10,000 SHORTER than the second part\'s list' % (-m1, -m2))
print('(their network in the run, set to size by Clermont-Jonquieres of the second part, gives Brie-Montlhery 13,110.59 where the base is 13,108.32: %.1f parts)' % ((13110.59 / 13108.32 - 1) * 1e4))
run = open(H + 'out/run.out', encoding='utf-8').read()
m = re.findall(r'the survey of 1740\s+(the route he chose|the route he rejected|all his angles)\s+I-K\s+([-+\d.]+)\s+K-L\s+([-+\d.]+)\s+I-L\s+([-+\d.]+)\s+L-N\s+([-+\d.]+)\s+I-N\s+([-+\d.]+)', run)
print('\nTHE FIVE NORTHERN LINES by the survey of 1740 taken at the size of its first part (parts in 10,000; minus = Picard too long)')
for lab, sh in (('as in the run (the second part\'s list)', 0.0), ('at the size of its first series', m1), ('at the size of its second series', m2)):
    for r in m:
        v = [float(x) + sh for x in r[1:]]
        print('   %-40s %-22s I-K %+5.1f  K-L %+5.1f  I-L %+5.1f  L-N %+5.1f  I-N %+5.1f   the triangle\'s mean %+5.1f' % ((lab, r[0]) + tuple(v) + (sum(v[:3]) / 3,)))

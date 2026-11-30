"""R1244, after the reports: the two largest multisets of t_e1.py (kind c) under (4,4,4,4,4), read from its output file,
counted again by lib20.count (the second counter) and by p20.pieces.  ASSERTED: the two totals agree with 184756 + 'out'."""
import re, sys
import lib20, p20
for key in ('largest bad outside F_0:', 'largest bad outside F_0 with |O*(C)| = 146:'):
    line = next(l for l in open('t_e1-c-11.out') if key in l)
    m = re.search(r': (\d+) on Z_(\d+) \[([0-9, ]+)\]', line); out, n, B = int(m.group(1)), int(m.group(2)), [int(x) for x in m.group(3).split(',')]
    r = p20.pieces(B, n); tot = lib20.count(B, n); assert r['out'] == out and tot == 184756 + out, (out, r['out'], tot)
    print('%s %d on Z_%d %s: by p20 %d = %d + %d + %d (E, III outside N\', S\' u N\'), |O*(C)| = %d, |S\'| = %d, |N\'| = %d; by lib20.count %d = 184756 + %d (asserted)'
          % (key, out, n, B, r['out'], r['E'], r['III-N'], r['SuN'], r['Ostar'], r['S'], r['N'], tot, out), flush=True)
    for q in (5, 7): print('   classes modulo %d: %s' % (q, p20.cl(B, q)))

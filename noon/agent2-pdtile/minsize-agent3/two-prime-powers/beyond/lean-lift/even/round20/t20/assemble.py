"""T20: puts result.md together from the parts; every number marked @@NAME@@ is filled in from tables20.py or from a
named output file, not typed."""
import io, sys, contextlib, re
import tables20 as t
def table():
    out = ['| 3-split | equal sums | II other | III | N′ | row | row + 184756 | |', '|---|---|---|---|---|---|---|---|']
    for s in t.SPLITS:
        e, ii, iii = t.row(s); tot = t.ROW[s]; o = t.row_rules_only(s)[2]; e2, ii2, iii2 = t.row2(s); tot2 = t.ROW2[s]
        name = str(s).replace(' ', '').replace(',)', ')')
        c_ii = str(ii) if ii2 == ii else '%d; %d §' % (ii, ii2)
        if s == (8, 8, 4): c_ii = '1120; 1056 under (4,4,4,4,4) § ‡'
        c_iii = (str(iii) if o == iii else '%d; %d †' % (o, iii)) + ('' if iii2 == iii else '; %d §' % iii2)
        c_row = (str(tot) if o == iii else '%d; %d †' % (t.ROWOLD[s], tot)) + ('' if tot2 == tot else '; %d §' % tot2 + (' ‡' if s == (8, 8, 4) else ''))
        last = 'closed' if tot <= t.LIMIT else '**open** (%d above)' % (tot - t.LIMIT)
        if tot2 != tot: last += '; § ' + ('closed (%d to spare)' % (t.LIMIT - tot2) if tot2 <= t.LIMIT else '**open** (%d above)' % (tot2 - t.LIMIT))
        out.append('| %s | %d | %s | %s | %d | %s | %s | %s |' % (name, e, c_ii, c_iii, t.NSTAR, c_row, str(tot + 184756) + ('' if tot2 == tot else '; %d §' % (tot2 + 184756)), last))
    return '\n'.join(out)
def table_as_returned():
    out = ['| 3-split | equal sums | II other | III | N′ | row | row + 184756 | |', '|---|---|---|---|---|---|---|---|']
    for s in t.SPLITS:
        e, ii, iii = t.row(s); tot = t.ROW[s]; o = t.row_rules_only(s)[2]
        name = str(s).replace(' ', '').replace(',)', ')')
        out.append('| %s | %d | %d | %s | %d | %s | %d | %s |' % (name, e, ii, iii if o == iii else '%d; %d †' % (o, iii), t.NSTAR, tot if o == iii else '%d; %d †' % (t.ROWOLD[s], tot), tot + 184756, 'closed' if tot <= t.LIMIT else '**open** (%d above)' % (tot - t.LIMIT)))
    return '\n'.join(out)
nm = lambda s: str(s).replace(' ', '')
order = sorted(t.ROW.items(), key=lambda kv: -kv[1]); oldorder = sorted(t.ROWOLD.items(), key=lambda kv: -kv[1])
(oc, mc), (o1, z1), (o2, z2), j = t.P866AT
SUB = {'P866': t.P866, 'TABLE': table(), 'MAXROW': order[0][1], 'UPPER': 184756 + order[0][1],
       'NCLOSED': sum(1 for v in t.ROW.values() if v <= t.LIMIT), 'NOPEN': sum(1 for v in t.ROW.values() if v > t.LIMIT),
       'OPENLIST': ', '.join('%s: %d' % (nm(k), v) for k, v in order if v > t.LIMIT),
       'NCLOSEDOLD': sum(1 for v in t.ROWOLD.values() if v <= t.LIMIT), 'OPENOLD': ', '.join('%s: %d' % (nm(k), v) for k, v in oldorder if v > t.LIMIT),
       'GAP866': t.ROW[(8, 6, 6)] - t.LIMIT,
       'P866AT': '|O_C| = %d, z_C = %d, (|O_t|, z_t) = (%d, %d) and (%d, %d) for the classes of six, and the levels in the order %s (ranks of j_C, j_1, j_2)' % (oc, mc, o1, z1, o2, z2, nm(j)),
       'ROW1622': t.ROW[(16, 2, 2)], 'ROW1442': t.ROW[(14, 4, 2)], 'ROOM1442': t.LIMIT - t.ROW[(14, 4, 2)]}
import os
SUB['NOW'] = os.environ['NOWUTC']
order2 = sorted(t.ROW2.items(), key=lambda kv: -kv[1])
SUB.update({'MAXROW2': order2[0][1], 'UPPER2': 184756 + order2[0][1], 'NCLOSED2': sum(1 for v in t.ROW2.values() if v <= t.LIMIT), 'NOPEN2': sum(1 for v in t.ROW2.values() if v > t.LIMIT),
            'OPENLIST2': ', '.join('%s: %d' % (nm(k), v) for k, v in order2 if v > t.LIMIT), 'GAP1064': t.ROW2[(10, 6, 4)] - t.LIMIT})
assert order2[0][0] == (16, 2, 2)
SUB['TRADE'] = '; '.join('%s: %d' % (nm(k), t.LIMIT - t.row(k)[0] - t.row(k)[2]) for k, v in order if v > t.LIMIT)
text = ''
for p in sys.argv[2:]: text += open(p).read().rstrip('\n') + '\n\n'
for k, v in SUB.items(): text = text.replace('@@%s@@' % k, str(v))
def _out(m):
    name, width = m.group(1), int(m.group(2)); lines = open(name).read().rstrip('\n').split('\n')
    return '```\n' + '\n'.join(l if len(l) <= width else l[:width] + ' …' for l in lines) + '\n```'
text = re.sub(r'@@OUT:([A-Za-z0-9_.-]+):([0-9]+)@@', _out, text)
left = re.findall(r'@@[A-Z0-9]+@@', text)
assert not left, left
open(sys.argv[1], 'w').write(text)
print('written %s: %d characters, %d words' % (sys.argv[1], len(text), len(text.split())))

# sum102.py : puts the print-outs of run102.sh together (the 89 patterns of the sixth process and the five parts of pattern 9) and holds
# them against the dry plan (dry-6-17-5-3.out): every one of the 90 patterns kept must be there once, with as many graphs put through as
# the plan says.  Writes full-6-17-5-3.out.  Every figure is read from the print-outs.
import re, sys, glob
D = '/home/agent2/crosses-dims/alike/ringsq/'
plan = {}
for ln in open(D + 'dry-6-17-5-3.out', encoding='utf-8'):
    m = re.match(r'\s+(\d+): inside (\[[^\]]*\]), between (\[[^\]]*\]) \(ring sums in (\d+) ways\): (\d+) graphs, (\d+) after the multipliers', ln)
    if m: plan[int(m.group(1))] = (m.group(2), m.group(3), int(m.group(5)), int(m.group(6)))
assert len(plan) == 90 and sorted(plan) == list(range(90))
LINE = re.compile(r'\s+(\d+): inside (\[[^\]]*\]), between (\[[^\]]*\]) \(ring sums in (\d+) ways\): (\d+) graphs, (\d+) after the multipliers \(ring (\d) apart; numbers asked for: (\d)\)(?: \(part (\d) of (\d)\))?; put through: (\d+); pass modulo Q: (\d+); of these pass in floating point too: (\d+); with a packing: (\d+); none: (\d+); not decided: (\d+) \((\d+) s\)')
got = {}; extra = []
files = [D + 'full-6-17-5-3.others.out'] + sorted(glob.glob(D + 'full-6-17-5-3.p9-part-*-of-5.out')); assert len(files) == 6, files
for f in files:
    txt = open(f, encoding='utf-8').read().split('\n'); assert txt[0].startswith('6 rings of 17 points, 5 neighbours, 3 layers: 639 patterns of sizes that join the rings; ruled out by the ring sums: 549; kept: 90'), f
    assert [x for x in txt if x.strip()][-1].startswith('6 rings of 17 points, 5 neighbours, 3 layers'), 'not finished: ' + f
    for ln in txt[1:]:
        m = LINE.match(ln)
        if m:
            i = int(m.group(1)); assert (m.group(2), m.group(3), int(m.group(5)), int(m.group(6))) == plan[i], ln; assert m.group(8) == '3'
            got.setdefault(i, []).append(dict(part=m.group(9), through=int(m.group(11)), passq=int(m.group(12)), passf=int(m.group(13)), yes=int(m.group(14)), no=int(m.group(15)), und=int(m.group(16)), secs=int(m.group(17))))
        elif ln.strip() and not ln.startswith('6 rings of 17'): extra.append(ln)
assert sorted(got) == list(range(90)), sorted(set(range(90)) - set(got))
for i, parts in got.items():
    if i == 9: assert sorted(p['part'] for p in parts) == ['1', '2', '3', '4', '5']
    else: assert len(parts) == 1 and parts[0]['part'] is None
    assert sum(p['through'] for p in parts) == plan[i][3], (i, sum(p['through'] for p in parts), plan[i][3])
S = lambda k: sum(p[k] for parts in got.values() for p in parts)
out = []
out.append('6 rings of 17 points, 5 neighbours, 3 layers (ringsq.py, the print-outs of run102.sh put together):')
out.append('   patterns of sizes that join the rings: 639; ruled out by the ring sums: 549; kept: 90')
out.append('   graphs in the 90 patterns (0 in the sets of a tree): %d; after the multipliers: %d; put through the sieve: %d (every pattern whole)' % (sum(v[2] for v in plan.values()), sum(v[3] for v in plan.values()), S('through')))
out.append('   pass modulo Q: %d; of these pass in floating point too: %d; with a packing: %d; none: %d; not decided: %d' % (S('passq'), S('passf'), S('yes'), S('no'), S('und')))
out.append('   seconds of the processes, added: %d; the largest pattern (number 9, one jump between every two rings): %d graphs after the multipliers, in 5 parts' % (S('secs'), plan[9][3]))
if extra: out.append('   OTHER LINES in the print-outs: %d' % len(extra)); out += ['      ' + x[:300] for x in extra[:40]]
open(D + 'full-6-17-5-3.out', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('\n'.join(out))

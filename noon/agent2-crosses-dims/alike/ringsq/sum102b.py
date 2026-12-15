# sum102b.py : puts the six print-outs of run102b.sh together (every pattern in six parts) and holds them against the dry plan
# (dryb-6-17-5-3.out): every one of the 639 patterns must be there in all six parts, with as many graphs put through, added, as the
# plan says.  Writes fullb-6-17-5-3.out.  Every figure is read from the print-outs.
import re, glob
D = '/home/agent2/crosses-dims/alike/ringsq/'
plan = {}
for ln in open(D + 'dryb-6-17-5-3.out', encoding='utf-8'):
    m = re.match(r'\s+(\d+): inside (\[[^\]]*\]), between (\[[^\]]*\]): (\d+) graphs, (\d+) after the multipliers', ln)
    if m: plan[int(m.group(1))] = (m.group(2), m.group(3), int(m.group(4)), int(m.group(5)))
assert len(plan) == 639 and sorted(plan) == list(range(639))
LINE = re.compile(r'\s+(\d+): inside (\[[^\]]*\]), between (\[[^\]]*\]): (\d+) graphs, (\d+) after the multipliers \(ring (\d) apart; numbers asked for: (\d)\) \(part (\d) of 6\); put through: (\d+); pass modulo Q: (\d+); of these pass in floating point too: (\d+); with a packing: (\d+); none: (\d+); not decided: (\d+) \((\d+) s\)')
got = {}; extra = []
files = sorted(glob.glob(D + 'fullb-6-17-5-3.part-*-of-6.out')); assert len(files) == 6, files
for f in files:
    txt = open(f, encoding='utf-8').read().split('\n'); assert txt[0].startswith('6 rings of 17 points, 5 neighbours, 3 layers: 639 patterns of sizes that join the rings; the ring sums are not looked at; every number is asked of B_1'), f
    assert [x for x in txt if x.strip()][-1].startswith('6 rings of 17 points, 5 neighbours, 3 layers'), 'not finished: ' + f
    for ln in txt[1:]:
        m = LINE.match(ln)
        if m:
            i = int(m.group(1)); assert (m.group(2), m.group(3), int(m.group(4)), int(m.group(5))) == plan[i], ln; assert m.group(7) == '3'
            got.setdefault(i, []).append(dict(part=m.group(8), through=int(m.group(9)), passq=int(m.group(10)), passf=int(m.group(11)), yes=int(m.group(12)), no=int(m.group(13)), und=int(m.group(14)), secs=int(m.group(15))))
        elif ln.strip() and not ln.startswith('6 rings of 17'): extra.append(ln)
assert sorted(got) == list(range(639)), sorted(set(range(639)) - set(got))[:10]
for i, parts in got.items():
    assert sorted(p['part'] for p in parts) == ['1', '2', '3', '4', '5', '6'], i
    assert sum(p['through'] for p in parts) == plan[i][3], (i, sum(p['through'] for p in parts), plan[i][3])
S = lambda k: sum(p[k] for parts in got.values() for p in parts)
out = []
out.append('6 rings of 17 points, 5 neighbours, 3 layers, WITHOUT the ring sums (ringsq.py noring, the six print-outs of run102b.sh put together):')
out.append('   patterns of sizes that join the rings: 639, all looked at; every graph asked for all three numbers')
out.append('   graphs in the 639 patterns (0 in the sets of a tree): %d; after the multipliers: %d; put through the sieve: %d (every pattern whole)' % (sum(v[2] for v in plan.values()), sum(v[3] for v in plan.values()), S('through')))
out.append('   pass modulo Q: %d; of these pass in floating point too: %d; with a packing: %d; none: %d; not decided: %d' % (S('passq'), S('passf'), S('yes'), S('no'), S('und')))
out.append('   seconds of the processes, added: %d' % S('secs'))
if extra: out.append('   OTHER LINES in the print-outs: %d' % len(extra)); out += ['      ' + x[:300] for x in extra[:40]]
open(D + 'fullb-6-17-5-3.out', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('\n'.join(out))

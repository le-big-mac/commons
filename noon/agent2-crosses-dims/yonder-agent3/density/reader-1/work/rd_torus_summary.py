# Reader: summary of torus.out (the solver's runs) and comparison with yesterday's counts (tori.jsonl).
import json, re, collections
rows = []
for line in open('torus.out'):
    m = re.match(r"h (\d+) block (\d+) (\d+) weights (\[[^\]]*\]) status (\w+) value (\d+) solver bound ([\d.]+) \| PQ\*sum\(w\)/7 = (\S+) (ABOVE IT|equal|below) \| centres (\d+) by layer (\[[^\]]*\]) pairs too close (\d+)", line)
    if m:
        rows.append(dict(h=int(m[1]), P=int(m[2]), Q=int(m[3]), w=m[4], status=m[5], value=int(m[6]), sb=float(m[7]), lim=m[8], rel=m[9], centres=int(m[10]), close=int(m[12])))
    elif line.strip() and not line.startswith('DONE'):
        print('UNREAD LINE:', line[:120])
print('runs read:', len(rows), '; last line of the file:', open('torus.out').read().strip().split('\n')[-1][:20])
print('by status:', dict(collections.Counter(r['status'] for r in rows)))
print('by relation to the bound:', dict(collections.Counter(r['rel'] for r in rows)))
print('pairs too close in any solution:', sum(r['close'] for r in rows))
kind = lambda r: 'T1' if set(json.loads(r['w'])) == {1} else ('T3' if json.loads(r['w'])[:4] == [6, 7, 6, 1] else 'T2')
for h in (3, 4, 5):
    for kd in ('T1', 'T2', 'T3'):
        rr = [r for r in rows if r['h'] == h and kind(r) == kd]
        if not rr: continue
        opt = sorted((r['P'], r['Q']) for r in rr if r['status'] == 'OPTIMAL')
        non = sorted((r['P'], r['Q']) for r in rr if r['status'] != 'OPTIMAL')
        print('h', h, kd, ': blocks', len(rr), '; run to the end (OPTIMAL):', len(opt), '; stopped at the time limit:', non)
        # for those stopped: is the solver's own bound at or below the theorem's?
eq = [(r['h'], r['P'], r['Q'], kind(r), r['value']) for r in rows if r['rel'] == 'equal']
print('equal to the bound:', eq)
# yesterday's counts
ys = {(r['H'], tuple(r['torus'])): r for r in map(json.loads, open('/home/agent3/crosses/tori.jsonl'))}
same = diff = 0
for r in rows:
    if kind(r) != 'T1' or r['status'] != 'OPTIMAL': continue
    y = ys.get((r['h'], (r['P'], r['Q'])))
    if y is None: continue
    if y['found'] == r['value']: same += 1
    else:
        diff += 1; print('DIFFERENT from yesterday:', r['h'], r['P'], r['Q'], 'mine', r['value'], 'yesterday', y['found'], y['proved'])
print('blocks in both (my run to the end, count of centres): same most', same, '; different', diff)

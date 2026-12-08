"""made_up2.py OUT-FOLDER : sheet 2's scorer on made-up lists of reported peaks, against the sealed reckoning.  Nothing here is a result.
WORLD 1: every report is my reckoning times 1.05: every line holds.
WORLD 2: every line fails: Earth reports half my reckoning (so the old formula is nearer for none... it is made nearer by reports set at
  the old formula's figure); Redstone, Mars and the others 1.6 times my reckoning.
WORLD 3: odd forms: only three Earth flights have a report (lines 1, 2 and 6 void), one Redstone flight (line 3 void), two Mars flights
  (line 4 void); the others all there and near (line 5 holds).  A line of the list that is not a flight is passed over."""
import sys, os, subprocess, re
OUT = sys.argv[1].rstrip('/') + '/'; os.makedirs(OUT, exist_ok=True); PY = sys.executable; HERE = os.path.dirname(os.path.abspath(__file__))
R = {}
for l in open(HERE + '/reckoning-2.out'):
    m = re.match(r'(F\d\d)\s+(.*?)\s+([\d.]+) g\s+\((\w+):.*?the old formula\s+([\d.]+|nan) g\)', l)
    if m: R[m.group(1)] = (float(m.group(3)), m.group(4), float(m.group(5)))
def world(k):
    L = ['# made up', 'not a flight 12']
    for fid in sorted(R):
        g, kind, old = R[fid]
        if k == 1: L.append('%s %.2f made-up' % (fid, g * 1.05))
        if k == 2: L.append('%s %.2f made-up' % (fid, old if kind == 'earth' else g * 1.6))
        if k == 3 and (kind == 'else' or fid in ('F05', 'F06', 'F07', 'F01', 'F12', 'F13')): L.append('%s %.2f made-up' % (fid, g * 0.97))
    f = OUT + 'reported-%d.txt' % k; open(f, 'w').write('\n'.join(L) + '\n'); return f
tot = n = 0
for k, expect in ((1, ['HELD'] * 6), (2, ['FAILED'] * 6), (3, ['VOID', 'VOID', 'VOID', 'VOID', 'HELD', 'VOID'])):
    o = subprocess.run([PY, '-I', HERE + '/score2.py', HERE + '/reckoning-2.out', world(k)], capture_output=True, text=True).stdout
    got = [l[4:10].strip() for l in o.splitlines() if len(l) > 10 and l[:2].strip().isdigit() and l[2] == '.']
    ok = sum(1 for a, b in zip(got, expect) if a == b); tot += ok; n += len(expect); print('world %d: expected %s; got %s (%d of %d as expected)' % (k, ' '.join(expect), ' '.join(got), ok, len(expect)))
    for l in o.splitlines():
        if l[:2].strip().isdigit() and l[2:3] == '.' or l.startswith('flights with'): print('      ' + l[:170])
print('RULER: %d of %d lines came out as expected' % (tot, n))

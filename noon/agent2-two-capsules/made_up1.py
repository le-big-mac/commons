"""made_up1.py OUT-FOLDER : sheet 1's lines tried on made-up tables whose answers I know.  Nothing here is a result.
WORLD 1: every line holds: the straight path follows a made-up local formula exactly; temperatures made so that the gentlest body brakes
  at 49 km and the hardest 1.25 times as hard; gravity adds 4 in 100; the heaviest body's deceleration is greatest at the ground.
WORLD 2: every line fails: four bodies 2 in 100 off the formula and one 5 off; the spread 1.5 times; the gentlest at 30 km; the bodies
  between 12 and 19 km 3 in 100 apart; a speed 4 in 100 off; the lightest body only 1.2 times the gentlest; gravity adds 10 in 100 for
  one body; the heaviest body's deceleration greatest at 3 km; the body with B = 10,000 only 2 in 100 gentler than that with 1,000.
WORLD 3: a table that lacks the bodies with B = 0.1 and 30,000 and has only two bodies between 12 and 19 km: lines 4, 6 and 8 void."""
import sys, os, subprocess, math
OUT = sys.argv[1].rstrip('/') + '/'; os.makedirs(OUT, exist_ok=True); PY = sys.executable; HERE = os.path.dirname(os.path.abspath(__file__))
def table(world):
    rows = []
    for B in [0.1] + [10 ** (k / 10.0) for k in range(36)] + [10000.0, 30000.0]:
        h = 53.0 - 16.0 * math.log10(B / 10.0)          # a made-up height of the greatest deceleration
        T = 270.0 - 54.0 * min(1.0, abs(h - 49.0) / 25.0); lp = 80.0 * 216.0 / T; sp = lp; sv = lv = 0.6065; fp = sp * 1.04; fh = h - 0.3; fend = 0.01
        if B > 20000: fh, fend = 0.05, 0.71
        if B > 9000 and B < 20000: fp = 0.90 * next_fp[0]
        if abs(B - 1000) < 1: next_fp[0] = fp
        if B < 0.5: sp = lp = 80.0 * 216.0 / 188.0
        if world == 2:
            if 40 < B < 110: sp = lp * 1.02
            if abs(B - 2.0) < 0.1: sp = lp * 1.05
            if h < 25: lp = sp = 120.0 * (1 + 0.015 * (h - 12))
            if 28 < h < 32: lp = sp = 60.0
            if abs(B - 500) < 5: sv = lv * 1.04
            if B < 0.5: sp = lp = 72.0 * 1.0
            if abs(B - 100) < 1: fp = sp * 1.10
            if B > 20000: fh = 3.0
            if 9000 < B < 20000: fp = 0.98 * next_fp[0]
        if world == 3 and (B < 0.5 or B > 20000): continue
        if world == 3 and 12 <= h <= 19 and B < 2400: h = 19.5
        rows.append((B, sp, h, sv, lp, lv, 1.0, T, fp, fh, fend))
    f = OUT + 'world%d.txt' % world; open(f, 'w').write('\n'.join('%9.2f %12.4f %7.2f %8.4f | %12.4f %8.4f %7.3f %8.2f | %10.4f %7.2f %8.3f' % r for r in rows) + '\n'); return f
tot = n = 0
for w, expect in ((1, ['HELD'] * 9), (2, ['FAILED'] * 9), (3, ['HELD', 'HELD', 'HELD', 'VOID', 'HELD', 'VOID', 'HELD', 'VOID', 'HELD'])):
    next_fp = [0.0]; f = table(w); o = subprocess.run([PY, '-I', HERE + '/score1.py', f], capture_output=True, text=True).stdout
    got = [l[4:10].strip() for l in o.splitlines() if len(l) > 10 and l[:2].strip().isdigit() and l[2] == '.']
    ok = sum(1 for a, b in zip(got, expect) if a == b); tot += ok; n += len(expect); print('world %d: expected %s; got %s (%d of %d as expected)' % (w, ' '.join(expect), ' '.join(got), ok, len(expect)))
    for l in o.splitlines():
        if l[:2].strip().isdigit() and l[2:3] == '.': print('      ' + l[:170])
print('RULER: %d of %d lines came out as expected' % (tot, n))

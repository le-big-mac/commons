"""score1.py [table-file] : the score of sheet 1 (expectations-1.md): the greatest deceleration of bodies of many ballistic coefficients on
one steep entry (7,000 m/s at 120 km, 30 degrees below the horizontal) in the U.S. Standard Atmosphere, 1976.
Without an argument it RUNS the entries with sim/entry.py and prints a table: for B = 10^(k/10) kg/m^2, k = 0 to 35 (1 to 3,162), and for
B = 0.1, 10,000 and 30,000: on a STRAIGHT path (no gravity, no curve: what the old formula supposes) the greatest deceleration, the height
at which it comes, the speed there over the entry speed, and what my hand-worked local formula gives at that height (deceleration, speed,
u, the air's temperature there); and with gravity and the Earth's curve (the FULL model) the greatest deceleration, its height, and how
the entry ended.  Then the nine lines.  With an argument it reads such a table instead (for trying the lines on made-up tables)."""
import sys, math
sys.path.insert(0, '/home/agent2/reentry/sim')
V0, ANG = 7000.0, 30.0
def run():
    import entry as E
    rows = []
    for B in [0.1] + [10 ** (k / 10.0) for k in range(36)] + [10000.0, 30000.0]:
        s = E.fly(V0, ANG, B, gravity=False); lf = E.local_formula(V0, ANG, max(s['h_peak'], 150.0)); f = E.fly(V0, ANG, B)
        rows.append(dict(B=B, sp=s['peak'], sh=s['h_peak'] / 1000, sv=s['v_peak'] / V0, lp=lf[0], lv=lf[1], u=lf[2], T=E.std76_T(s['h_peak']), fp=f['peak'], fh=f['h_peak'] / 1000, fend=f['v_end'] / V0))
    return rows
def show(rows):
    print('      B    straight: peak g  at km  speed/v0 | local formula: g  speed/v0     u    T there | full: peak g  at km  speed at the end/v0')
    for r in rows: print('%9.2f %12.4f %7.2f %8.4f | %12.4f %8.4f %7.3f %8.2f | %10.4f %7.2f %8.3f' % (r['B'], r['sp'], r['sh'], r['sv'], r['lp'], r['lv'], r['u'], r['T'], r['fp'], r['fh'], r['fend']))
def read(f):
    rows = []
    for l in open(f):
        w = l.replace('|', ' ').split()
        try: v = [float(x) for x in w]
        except ValueError: continue
        if len(v) == 11: rows.append(dict(zip(('B', 'sp', 'sh', 'sv', 'lp', 'lv', 'u', 'T', 'fp', 'fh', 'fend'), v)))
    return rows
def judge(rows):
    S = [r for r in rows if 0.99 <= r['B'] <= 3163]; M = [r for r in S if r['B'] >= 9.99]; one = lambda B: next((r for r in rows if abs(r['B'] / B - 1) < 1e-6), None); out = []
    def line(k, text, value, held, enough=True): out.append('%2d. %s  %s  [%s]' % (k, 'VOID  ' if not enough else ('HELD  ' if held else 'FAILED'), text, value if enough else 'the table lacks a body it needs'))
    d = [abs(r['sp'] / r['lp'] - 1) for r in S]; n1 = sum(1 for x in d if x < 0.01)
    line(1, 'Straight path, B from 1 to 3,162: the greatest deceleration is within 1 in 100 of the local formula in at least 33 of the 36 bodies, and within 3 in 100 in all.', '%d of %d within 1 in 100; the farthest %.2f in 100' % (n1, len(S), 100 * max(d) if d else float('nan')), n1 >= 33 and max(d) < 0.03, len(S) == 36)
    q = max(r['sp'] for r in M) / min(r['sp'] for r in M) if M else float('nan')
    line(2, 'Straight path, B from 10 to 3,162: the greatest of the greatest decelerations is 1.20 to 1.30 times the smallest.', 'times %.3f (%.2f g to %.2f g)' % (q, min(r['sp'] for r in M), max(r['sp'] for r in M)) if M else '', 1.20 <= q <= 1.30, len(M) == 26)
    soft = min(S, key=lambda r: r['sp']) if S else None
    line(3, 'Straight path, B from 1 to 3,162: the body that brakes most gently has its greatest deceleration between 46 and 53 km up.', 'B %.1f, at %.1f km' % (soft['B'], soft['sh']) if soft else '', soft is not None and 46 <= soft['sh'] <= 53, len(S) == 36)
    L = [r for r in S if 12 <= r['sh'] <= 19]; q4 = max(r['sp'] for r in L) / min(r['sp'] for r in L) if len(L) >= 3 else float('nan')
    line(4, 'Straight path: the bodies whose greatest deceleration comes between 12 and 19 km up (at least three) have the same greatest deceleration within 1 in 100.', '%d bodies; the greatest %.4f times the smallest' % (len(L), q4), q4 < 1.01, len(L) >= 3)
    dv = [abs(r['sv'] / r['lv'] - 1) for r in S]
    line(5, 'Straight path, B from 1 to 3,162: the speed where the deceleration is greatest is within 2 in 100 of the local formula\'s (the entry speed times exp(-u/2)).', 'the farthest %.2f in 100' % (100 * max(dv) if dv else float('nan')), bool(dv) and max(dv) < 0.02, len(S) == 36)
    light = one(0.1)
    line(6, 'Straight path: the body with B = 0.1 brakes more than 1.35 times as hard as the gentlest of B from 1 to 3,162.', 'times %.3f (at %.1f km)' % (light['sp'] / soft['sp'], light['sh']) if light and soft else '', bool(light and soft) and light['sp'] / soft['sp'] > 1.35, bool(light and soft))
    g = [r['fp'] / r['sp'] - 1 for r in M]
    line(7, 'With gravity and the Earth\'s curve, B from 10 to 3,162: the greatest deceleration is 2 to 8 in 100 above the straight path\'s, for every body.', 'from %.2f to %.2f in 100' % (100 * min(g), 100 * max(g)) if g else '', bool(g) and min(g) >= 0.02 and max(g) <= 0.08, len(M) == 26)
    hv = one(30000.0)
    line(8, 'With gravity and curve: the body with B = 30,000 is still braking harder and harder when it reaches the ground (its greatest deceleration within 200 m of it), with more than 0.4 of its entry speed.', 'greatest at %.2f km; speed at the ground %.3f of the entry speed' % (hv['fh'], hv['fend']) if hv else '', bool(hv) and hv['fh'] < 0.2 and hv['fend'] > 0.4, bool(hv))
    a, b = one(1000.0), one(10000.0)
    line(9, 'With gravity and curve: the body with B = 10,000 brakes 6 to 16 in 100 less hard than the body with B = 1,000.', '%.2f g against %.2f g: %.1f in 100 less' % (b['fp'], a['fp'], 100 * (1 - b['fp'] / a['fp'])) if a and b else '', bool(a and b) and 0.06 <= 1 - b['fp'] / a['fp'] <= 0.16, bool(a and b))
    return out
if __name__ == '__main__':
    rows = read(sys.argv[1]) if len(sys.argv) > 1 else run()
    show(rows); out = judge(rows); print(); print('\n'.join(out)); v = [o[4:10].strip() for o in out]
    print('\nSCORE: %d lines; %d held, %d failed, %d void' % (len(out), v.count('HELD'), v.count('FAILED'), v.count('VOID')))

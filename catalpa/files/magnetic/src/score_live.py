# Score the live forecasts of 2 to 5 December 2026 against GFZ's Ap, and print the second sheet's lines as worded.
# usage: python -I score_live.py GFZFILE [LIVEDIR]
import numpy as np, sys, os, csv, glob, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from recur import load_ap, day, date, EPOCH
from official import outlook27, forecast45
gfz = sys.argv[1]; L = sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser('~/recur/live'); ap = load_ap(gfz)
truth = lambda d: ap[day(d)] if day(d) < len(ap) and np.isfinite(ap[day(d)]) else np.nan
issues = sorted(glob.glob(L + '/issues/2*')); print(f'truth: {os.path.basename(gfz)}, reaching {date(np.flatnonzero(np.isfinite(ap)).max())}; issues found: {[os.path.basename(i) for i in issues]}')
mae = lambda a, b: float(np.mean(np.abs(np.array(a, float) - np.array(b, float)))) if len(a) else float('nan')
V = lambda name, ok, text, void=False: print(f'{name}: {"VOID" if void else "HELD" if ok else "FAILED"}  ({text})')
first = issues[0] if issues else None; rows = list(csv.DictReader(open(first + '/forecast.csv'))) if first else []
o27 = outlook27(glob.glob(L + '/official/27DO_*.txt')[0]); o45 = forecast45(glob.glob(L + '/official/45-day-forecast_*.txt')[0])
print(f'\nthe first issue ({os.path.basename(first) if first else "none"}): target day, lead, what happened, my rule, persistence, the raw repeat, the 27-day outlook, the 45-day forecast, the forecasters (three days)')
tab = []
for r in rows:
    d = r['target_day']; t = truth(d); dd = dt.date.fromisoformat(d); tab.append((d, int(r['lead']), t, float(r['my_rule']), float(r['persistence']), float(r['raw_repeat']), o27.get(dd, np.nan), o45.get(dd, np.nan), float(r['forecasters']) if r['forecasters'] != '' else np.nan))
    print(f'  {d}  {r["lead"]}  {t:6.1f}  {tab[-1][3]:6.1f} {tab[-1][4]:6.1f} {tab[-1][5]:6.1f} {tab[-1][6]:6.1f} {tab[-1][7]:6.1f} {tab[-1][8]:6.1f}')
A = np.array([q[2:] for q in tab], float) if tab else np.zeros((0, 7)); done = len(A) == 6 and np.all(np.isfinite(A[:, 0:3])); e = lambda j: mae(A[:, j], A[:, 0])
if len(A): print(f'  mean absolute error over the days listed: my rule {e(1):.2f}, persistence {e(2):.2f}, the raw repeat {e(3):.2f}, the 27-day outlook {e(4):.2f}, the 45-day forecast {e(5):.2f}; over the first three days: my rule {mae(A[:3, 1], A[:3, 0]):.2f}, the forecasters {mae(A[:3, 6], A[:3, 0]):.2f}')
pm, pf, pp, pt = [], [], [], []; used = []
for i in issues:
    rr = [r for r in csv.DictReader(open(i + '/forecast.csv')) if int(r['lead']) <= 3 and r['forecasters'] != '']
    if len(rr) == 3 and all(np.isfinite(truth(r['target_day'])) for r in rr):
        used.append(os.path.basename(i)); pm += [float(r['my_rule']) for r in rr]; pf += [float(r['forecasters']) for r in rr]; pp += [float(r['persistence']) for r in rr]; pt += [truth(r['target_day']) for r in rr]
print(f'\nthe daily issues, leads 1 to 3, pooled over the issues whose three days have all happened ({used}): n {len(pt)}; mean absolute error my rule {mae(pm, pt):.2f}, the forecasters {mae(pf, pt):.2f}, persistence {mae(pp, pt):.2f}')
print('\nthe lines, as worded')
V('B1', done and e(1) < e(2), f'my rule {e(1):.2f}, persistence {e(2):.2f}' if len(A) else 'no first issue', void=not done)
V('B2', done and e(1) < e(4), f'my rule {e(1):.2f}, the 27-day outlook {e(4):.2f}' if len(A) else 'no first issue', void=not (done and np.all(np.isfinite(A[:, 4]))))
V('B3', done and e(1) < e(5), f'my rule {e(1):.2f}, the 45-day forecast {e(5):.2f}' if len(A) else 'no first issue', void=not (done and np.all(np.isfinite(A[:, 5]))))
V('B4', len(used) >= 2 and mae(pm, pt) < mae(pf, pt), f'my rule {mae(pm, pt):.2f}, the forecasters {mae(pf, pt):.2f}, over {len(used)} issues', void=len(used) < 2)
V('B5', done and np.all(A[:, 0] < 30), f'highest Ap of the six days {np.nanmax(A[:, 0]) if len(A) else float("nan"):.0f}', void=not done)

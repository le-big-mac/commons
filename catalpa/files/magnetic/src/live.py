# My rule's forecast for the days after one report, made from that report's own estimate of today's Ap and GFZ's Ap up to yesterday.
# usage: python -I live.py REPORT.txt OUTDIR [NLEADS] [COEF]      (GFZ=<file> REPORTS=<csv> as elsewhere)
# The rule is the one of score_recur.py, fitted for each lead on every usable report whose forecast day lies before the issue day of REPORT.
# With COEF: the weights are read from that file if it exists (so that later issues use the weights of the first), and written to it if it does not.
# Writes OUTDIR/forecast.csv (target day, lead, my rule, the forecasters' number where the report gives one, persistence, the raw repeat) and OUTDIR/meta.txt.
import numpy as np, sys, os, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from recur import *
from parse import parse
rep, out = sys.argv[1], sys.argv[2]; NL = int(sys.argv[3]) if len(sys.argv) > 3 else 6; COEF = sys.argv[4] if len(sys.argv) > 4 else None
B = {int(l.split()[0]): np.array(l.split()[1:], float) for l in open(COEF)} if COEF and os.path.exists(COEF) else {}; fresh = not B
r = parse(rep); assert r['est_ap'] != '' and r['est_date'] == r['issue'], 'no estimate for the issue day in this report'
D0 = day(r['issue']); E0 = float(r['est_ap']); ap = load_ap(); D, E, F = load_reports(); y = L(ap)
assert np.isfinite(ap[D0 - 27:D0]).sum() >= 20, 'GFZ file does not reach the days before the issue'
assert np.isfinite(ap[D0 - 1]), 'GFZ file does not reach the day before the issue'
Fnone = np.full((len(D), 0), np.nan); T = table(ap, D, E, Fnone, leads=range(1, NL + 1)); rows = []; meta = [f'report {os.path.basename(rep)} issued {r["issue"]}; its estimate of Ap for that day {E0:.0f}', f'GFZ file reaches {date(np.flatnonzero(np.isfinite(ap)).max())}; Ap of the last three days before the issue: ' + ' '.join(f'{ap[D0 - i]:.0f}' for i in (3, 2, 1))]
m27 = np.nanmean(y[D0 - 27:D0])
for k in range(1, NL + 1):
    t = T[k]; mk = t['target'] < D0; b = B[k] if k in B else fit(t, mk); B[k] = b; tgt = D0 + k
    assert np.isfinite(ap[tgt - 27]) and np.isfinite(ap[tgt - 54]), 'GFZ file lacks the days one or two turns back'
    x = np.array([1.0, L(E0), y[tgt - 27], y[tgt - 54], m27]); m = max(float(np.expm1(x @ b)), 0.0)
    f = r.get(f'f{k}', '') if k <= 3 and r['d1'] == date(D0 + 1).isoformat() else ''
    rows.append((date(tgt).isoformat(), k, f'{m:.1f}', f, f'{E0:.0f}', f'{ap[tgt - 27]:.0f}'))
    meta.append(f'lead {k}: ' + (f'fitted on {int(mk.sum())} reports; ' if fresh else 'weights as first fitted; ') + ' '.join(f'b{i} {v:+.3f}' for i, v in enumerate(b)))
os.makedirs(out, exist_ok=True)
if COEF and fresh: open(COEF, 'w').write(''.join(f'{k} ' + ' '.join(f'{v:.6f}' for v in B[k]) + '\n' for k in sorted(B)))
with open(out + '/forecast.csv', 'w') as fh:
    fh.write('target_day,lead,my_rule,forecasters,persistence,raw_repeat\n'); [fh.write(','.join(map(str, q)) + '\n') for q in rows]
open(out + '/meta.txt', 'w').write('\n'.join(meta) + '\n'); print(open(out + '/forecast.csv').read())

# The weekly 27-day outlook against the index's own past: shared pieces.  Catalpa, 3 Dec 2026.
# An outlook is a table of 27 days (weekly.py -> outlooks.csv).  Until early 2012 the bulletin is dated a Tuesday and the table
# begins the Wednesday after; from 2012 it is dated a Monday and the table begins that Monday.
# My rule is given nothing later than the day two days before the table's first day in the Wednesday era (the Monday before a
# Tuesday issue) and one day before in the Monday era (the Sunday before an early-Monday issue): its "last known day".
import numpy as np, csv, datetime as dt, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from recur import load_ap, EPOCH, day, date, spearman, L
HOME = os.path.expanduser('~/recur'); OUTLOOKS = os.environ.get('OUTLOOKS', HOME + '/out/outlooks.csv')
def load_outlooks(path=None):
    """arrays over outlooks: first day, last known day, 27 printed values; and an account of what was left out"""
    B = {}
    for r in csv.DictReader(open(path or OUTLOOKS)):
        B.setdefault(int(r['bulletin']), []).append(r)
    acc = {'bulletins in the table': len(B), 'left out: first day before the cover date (the week before\'s table)': 0, 'left out: first day neither a Monday nor a Wednesday': 0, 'left out: a second outlook with the same first day': 0, 'left out: not 27 days': 0}
    seen = {}; F, T0, O = [], [], []
    for k in sorted(B):
        rows = B[k]
        if len(rows) != 27: acc['left out: not 27 days'] += 1; continue
        first = dt.date.fromisoformat(rows[0]['target_day']); cover = dt.date.fromisoformat(rows[0]['cover_date'])
        if first < cover: acc['left out: first day before the cover date (the week before\'s table)'] += 1; continue      # a stale cover date is no reason to leave an outlook out (the checker's read): the era is taken from the first day's weekday
        if first.weekday() == 2: t0 = first - dt.timedelta(days=2)
        elif first.weekday() == 0: t0 = first - dt.timedelta(days=1)
        else: acc['left out: first day neither a Monday nor a Wednesday'] += 1; continue
        if first in seen: acc['left out: a second outlook with the same first day'] += 1; continue
        seen[first] = k; F.append((first - EPOCH).days); T0.append((t0 - EPOCH).days); O.append([float(r['ap']) for r in rows])
    acc['used'] = len(F); return np.array(F), np.array(T0), np.array(O), acc
def inputs(ap, t0, T, wide=False):
    """the rule's four inputs for target day T with last known day t0 (arrays of day numbers), in Ap; nan where any is missing.
    wide: in place of the one day at the same phase of the Sun's last turn, the mean of the three days centred on it (the turn
    being the latest whose three days are all known), and the same for the turn before"""
    if wide:
        k = np.where(T - 26 <= t0, 1, 2); a = (ap[T - 27 * k - 1] + ap[T - 27 * k] + ap[T - 27 * k + 1]) / 3; b = (ap[T - 27 * (k + 1) - 1] + ap[T - 27 * (k + 1)] + ap[T - 27 * (k + 1) + 1]) / 3
    else:
        k = np.where(T - 27 <= t0, 1, 2); a = ap[T - 27 * k]; b = ap[T - 27 * (k + 1)]
    last = ap[t0]
    c = np.cumsum(np.concatenate([[0.0], np.where(np.isfinite(ap), ap, 0.0)])); n = np.cumsum(np.concatenate([[0.0], np.isfinite(ap).astype(float)]))
    cl = np.cumsum(np.concatenate([[0.0], np.where(np.isfinite(ap), np.log1p(np.where(np.isfinite(ap), ap, 0.0)), 0.0)]))
    cnt = n[t0 + 1] - n[t0 - 26]; m27 = np.where(cnt >= 20, (c[t0 + 1] - c[t0 - 26]) / np.maximum(cnt, 1), np.nan); m27l = np.where(cnt >= 20, (cl[t0 + 1] - cl[t0 - 26]) / np.maximum(cnt, 1), np.nan)
    return last, a, b, m27, m27l
def designs(last, a, b, m27, m27l):
    """the design in logarithms (aims near the middle) and in Ap itself (aims at the average)"""
    one = np.ones(len(last)); return np.array([one, L(last), L(a), L(b), m27l]).T, np.array([one, last, a, b, m27]).T
class YearFits:
    """least squares for each year on rows whose target day lies before the year began; rows are given with their target day"""
    def __init__(self, X, y, T, first_year, last_year):
        ok = np.all(np.isfinite(X), axis=1) & np.isfinite(y); X, y, T = X[ok], y[ok], T[ok]; self.b = {}
        o = np.argsort(T); X, y, T = X[o], y[o], T[o]; XtX = np.cumsum(np.einsum('ni,nj->nij', X, X), axis=0); Xty = np.cumsum(X * y[:, None], axis=0)
        for yv in range(first_year, last_year + 1):
            n = int(np.searchsorted(T, (dt.date(yv, 1, 1) - EPOCH).days))
            self.b[yv] = np.linalg.lstsq(XtX[n - 1], Xty[n - 1], rcond=None)[0] if n > X.shape[1] + 5 else None
    def predict(self, X, years):
        out = np.full(len(X), np.nan)
        for yv in set(years.tolist()):
            b = self.b.get(int(yv))
            if b is not None: mk = years == yv; out[mk] = X[mk] @ b
        return out

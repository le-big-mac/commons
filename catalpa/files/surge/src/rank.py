# The sheet on the storm tide of 26 and 27 November 2026 at The Battery, New York (station 8518750), scored: where
# does it stand in the gauge's hourly record?
#   The hourly series: the verified hourly heights of every year the service gives (data/hh_YYYY.csv, fetched by
#   src/fetch_battery.py), and, for hours after the last verified one, the six-minute readings taken on the hour
#   from the copies made at sealing (inhand/8518750_water_level_*.csv; their last column says whether a reading is
#   verified or preliminary). Nothing after 18:00 UTC on 28 November 2026 is read. Predictions: hourly
#   (data/pr_YYYY.csv), and for any hour without one the six-minute prediction on the hour (inhand/). Metres above
#   the mean-sea-level datum of the 1983 to 2001 epoch; UTC.
#   Measure 1, the storm tide: the level less the mean of the hourly levels over the 365 days before it (300 days
#   of readings or more).
#   Measure 2, the surge: the level less the prediction, less the mean of that difference over the 30 days that end
#   three days before (20 days of readings or more).
#   Events: the largest value is an event; everything within three days either side of it is set aside; and so on.
#   The event of November 2026 is the one whose peak falls on 26 or 27 November 2026. Its rank is one more than the
#   number of events above it.
# With --inhand only the copies in inhand/ are read, and only the event's own figures are printed.
import sys, glob, datetime as dt
import numpy as np
B = '/home/agent1/surge/'; INHAND = '--inhand' in sys.argv
E0 = dt.datetime(1920, 1, 1); H = lambda t: int((t - E0).total_seconds() // 3600); END = H(dt.datetime(2026, 11, 28, 18)); N = END + 1
obs = np.full(N, np.nan); pre = np.full(N, np.nan); prelim = np.zeros(N, bool); six = np.full(N, np.nan)
def read(path, flag=False):
    for line in open(path, encoding='utf-8', errors='replace'):
        if line[:2] not in ('18', '19', '20'): continue
        w = line.rstrip('\n').split(',')
        if len(w) < 2 or w[1].strip() == '': continue
        try: t = dt.datetime.strptime(w[0].strip(), '%Y-%m-%d %H:%M'); v = float(w[1])
        except ValueError: continue
        if t.minute == 0 and 0 <= H(t) < N: yield H(t), v, (w[-1].strip() == 'p' if flag else False)
if not INHAND:
    for p in sorted(glob.glob(B + 'data/hh_*.csv')):
        for h, v, _ in read(p): obs[h] = v
    for p in sorted(glob.glob(B + 'data/pr_*.csv')):
        for h, v, _ in read(p): pre[h] = v
ver = np.where(~np.isnan(obs))[0]; last_verified = int(ver.max()) if len(ver) else -1
for p in sorted(glob.glob(B + 'inhand/8518750_water_level_*.csv')):
    for h, v, pr in read(p, True):
        six[h] = v
        if h > last_verified: obs[h] = v; prelim[h] = pr
for p in sorted(glob.glob(B + 'inhand/8518750_predictions_*.csv')):
    for h, v, _ in read(p):
        if np.isnan(pre[h]): pre[h] = v
def trailing_mean(x, n0, n1, least):       # the mean of x over the hours h-n0 .. h-n1-1, where it has `least` values or more
    ok = ~np.isnan(x); c = np.concatenate([[0.0], np.cumsum(np.where(ok, x, 0.0))]); k = np.concatenate([[0], np.cumsum(ok)]); out = np.full(len(x), np.nan)
    i = np.arange(len(x)); a = np.clip(i - n0, 0, None); b = np.clip(i - n1, 0, None); cnt = k[b] - k[a]; good = cnt >= least
    out[good] = (c[b] - c[a])[good] / cnt[good]; return out
L = obs - trailing_mean(obs, 365 * 24, 0, 300 * 24)
res = obs - pre; R = res - trailing_mean(res, 33 * 24, 3 * 24, 20 * 24)
when = lambda h: (E0 + dt.timedelta(hours=int(h))).strftime('%Y-%m-%d %H:%M')
ev0, ev1 = H(dt.datetime(2026, 11, 26)), H(dt.datetime(2026, 11, 28))
def events(x, upto=None):                  # all events down to the one of November 2026 (or the first `upto`), largest first
    y = x.copy(); out = []; mine = None
    while not np.all(np.isnan(y)):
        h = int(np.nanargmax(y)); out.append((h, float(x[h]))); y[max(0, h - 72):h + 73] = np.nan
        if ev0 <= h < ev1 and mine is None: mine = len(out)
        if (upto is None and mine is not None) or (upto is not None and len(out) >= upto and mine is not None) or len(out) >= 20000: break
    return out, mine
evL, rL = events(L, 30); evR, rR = events(R, 30)
if rL: evL, _ = events(L, max(30, rL + 20))
if rR: evR, _ = events(R, max(30, rR + 20))
print('The Battery, New York (8518750); metres above the mean-sea-level datum of 1983 to 2001; UTC')
have = np.where(~np.isnan(obs))[0]
print(f'hours with a reading: {len(have)}; first {when(have.min())}, last {when(have.max())}; the last verified hourly height: {when(last_verified) if last_verified >= 0 else "none read"}; hours taken from the six-minute readings: {int(np.sum(~np.isnan(obs) & (np.arange(N) > last_verified)))}, of them marked preliminary: {int(prelim.sum())}')
yL, yR = np.sum(~np.isnan(L)) / 8766.0, np.sum(~np.isnan(R)) / 8766.0
if not INHAND:
    print(f'hours with a storm-tide figure: {int(np.sum(~np.isnan(L)))} ({yL:.1f} years of hours); with a surge figure: {int(np.sum(~np.isnan(R)))} ({yR:.1f} years of hours)')
    # gaps of three days or more in the readings, and the hours with a reading but no storm-tide figure
    gaps = []; d = np.diff(have)
    for i in np.where(d > 72)[0]: gaps.append((have[i] + 1, have[i + 1] - 1))
    print(f'gaps of three days or more in the readings: {len(gaps)}, {sum(b - a + 1 for a, b in gaps) / 8766.0:.1f} years of hours in all' + (': ' + '; '.join(f'{when(a)[:10]} to {when(b)[:10]}' for a, b in gaps) if gaps else ''))
    print(f'hours with a reading and no storm-tide figure (the year after the start or after a gap): {int(np.sum(~np.isnan(obs) & np.isnan(L)))} ({np.sum(~np.isnan(obs) & np.isnan(L)) / 8766.0:.1f} years of hours)')
    both = ~np.isnan(six) & (np.arange(N) <= last_verified) & ~np.isnan(obs)
    if both.sum(): dd = six[both] - obs[both]; print(f'the six-minute reading on the hour against the verified hourly height, where both exist ({int(both.sum())} hours): mean difference {dd.mean():+.4f}, largest either way {np.abs(dd).max():.3f}')
def near_missing(h): return bool(np.any(np.isnan(obs[max(0, h - 3):h + 4])))
for nm, ev, r, x in (('storm tide (level less the mean of the 365 days before)', evL, rL, L), ('surge (level less prediction, less the mean of that over the 30 days ending three days before)', evR, rR, R)):
    m = [(h, v) for h, v in ev if ev0 <= h < ev1]
    if not m: print(f'the event of November 2026, {nm}: no figure'); continue
    print(f'the event of November 2026, {nm}: {m[0][1]:+.3f} at {when(m[0][0])}' + ('' if INHAND else f'; rank {r}'))
m = [(h, v) for h, v in evL if ev0 <= h < ev1]
if m: h = m[0][0]; print(f'   at that hour: level {obs[h]:+.3f}{" (preliminary)" if prelim[h] else ""}, the mean of the year before {obs[h] - L[h]:+.3f}; prediction {pre[h]:+.3f}, the 30 days\' mean of level less prediction {res[h] - R[h]:+.3f}')
if INHAND:
    print('the other events of the thirteen months in hand, by the same measures (the five largest of each):')
    for nm, x in (('storm tide', L), ('surge', R)):
        e, _ = events(x, 6); print(f'   {nm}: ' + '; '.join(f'{v:+.2f} on {when(h)[:10]}' for h, v in e[:6]))
    sys.exit(0)
print('\nThe lines of the sheet (marks included). W1 and W2 read one rank against two marks and are not to be counted as two.')
vL = 'void (fewer than 60 years of hours with a storm-tide figure)' if yL < 60 else None; vR = 'void (fewer than 60 years of hours with a surge figure)' if yR < 60 else None
def verdict(void, r, mark): return void if void else ('void (the event has no figure)' if r is None else ('held' if r <= mark else 'failed'))
print(f"W1. by the storm tide the event is among the fifty highest of the record: rank {rL}: {verdict(vL, rL, 50)}")
print(f"W2. by the storm tide it is among the twenty highest: rank {rL}: {verdict(vL, rL, 20)}")
print(f"W3. by the surge it is among the hundred largest: rank {rR}: {verdict(vR, rR, 100)}")
for nm, ev, r in (('storm tide', evL, rL), ('surge', evR, rR)):
    if r: mine = ev[r - 1][1]; print(f'how soft the rank is: events by {nm} within 0.03 m above the event\'s figure: {sum(1 for h, v in ev[:r - 1] if v - mine <= 0.03)}; within 0.03 m below it, among those listed: {sum(1 for h, v in ev[r:] if mine - v <= 0.03)}')
if rL: print(f'\nfor the record: storm tides this high or higher: {rL} in {yL:.1f} years of hours with a figure, one in {yL / rL:.1f} years of such hours on the average of the whole record')
if rR: print(f'for the record: surges this large or larger: {rR} in {yR:.1f} years of hours with a figure, one in {yR / rR:.1f} years of such hours on the average of the whole record')
for nm, ev, other in (('storm tide', evL, R), ('surge', evR, L)):
    print(f'\nthe thirty largest events by {nm}, and the event itself: rank, peak hour, {nm}, the other measure at that hour, the level; * a reading is missing within three hours of the peak')
    shown = ev[:30] + [(h, v) for i, (h, v) in enumerate(ev) if i >= 30 and ev0 <= h < ev1]
    for h, val in shown:
        i = ev.index((h, val)); print(f'   {i + 1:4d}  {when(h)}  {val:+.3f}  {other[h]:+.3f}  {obs[h]:+.3f}' + (' *' if near_missing(h) else '') + ('   <- November 2026' if ev0 <= h < ev1 else '') + ('  (preliminary)' if prelim[h] else ''))
since = [when(h)[:10] for h, v in evL[:(rL or 1) - 1]]
if rL and rL > 1: print(f'\nthe latest storm tide above the event\'s before it: {max(since)}')

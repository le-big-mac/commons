# periods14k.py: periods14.py with the two sizes of the aberration that the six stars' rows give changed from 20.148 and 20.004 (the first version, every
# date taken from noon) to 20.172 and 20.039 (each morning row on the day the register gives it; ~/step1728/fixed/run.out and fixed/chandler3.out).
# Nothing else is changed. Made on 16 Dec 2026; run through ~/register/src/runfix.py.
"""AFTER-LOOK (16 Dec 2026, after the page on Chandler was staged; results of the yearly fits known): is the wave in the six zenith stars a
wave of a YEAR, or could it as well be one of fourteen months (the pole's own period, found by Chandler in 1891: 427 days by him, about 433
by today's reckoning)? A wave of period P days is fitted in place of the yearly term, for P from 200 to 700 days:
  a. to his 47 printed means of twenty days (weights: their numbers of observations), a constant and the wave;
  b. to the 516 rows in his reduction (Busch's columns, his three factors), a constant for each star and the wave;
  c. to the rows with today's aberration at each star's passage, the constant of aberration held at Struve's 20.4451;
  d. the same with the constant left free beside the wave;
  e. the same with the constant held at 20.172 and at 20.039.
For each: the size of the wave at 365.25, 427 and 433 days, the fall of the sum of squares it buys (in units of the leftover variance: a
wave has two unknowns, so chance alone gives about 2), and the period where the fall is greatest.
Then made-up tables on the real dates with NO wave: scatter 0.70 within a month and a zero that wanders from month to month by 0.26 (the
checker's sizes of report 107), or by 0.52: how often the greatest fall between 300 and 500 days is as large as the real one, and how
often the fall at 365.25 days is.
MENDED after the checker's report 111 (the draws of the made-up tables are the same as before; only tallies are added): the head of
chandler3.py no longer prints its own first line here; for each reckoning the periods between which the fall stays above half its greatest;
the stretch of days and how far apart two periods must lie to be told apart in it; the constant with no wave; in the made-up tables also
the fall at 427 days against the real one, the greatest over all the periods tried (200 to 700 days), and what one given period buys on
the mean.
usage: periods14.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import math, datetime, io, contextlib
src = open(os.path.expanduser('~/busch/rest/after/chandler3.py')).read(); ns = {'__name__': 'chandler3_as_module'}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src[:src.index("GROUPS = [")], 'chandler3.py', 'exec'), ns)          # its own first print is not wanted here
np, R, S0, stars, MEANS, names, table, P, rules, cat = (ns[k] for k in ('np', 'R', 'S0', 'stars', 'MEANS', 'names', 'table', 'P', 'rules', 'cat'))
SIX = ['GD', 'BD', 'S18', 'S03', 'S05', 'S11']; STRUVE = 20.4451; D0 = datetime.date(1727, 1, 1)
rows = []          # star index, day number, his reduction (northward), base (northward, aberration not yet taken off), today's aberration at the passage for a unit constant, (year, month)
for j, T in enumerate(SIX):
    st = R.cat_star(cat, names[T][1]); sn = float(rules[T])
    for q in table[T]:
        d = datetime.date(q['year'], q['month'], q['day'])
        if not d < datetime.date(1731, 3, 15): continue
        ins = S0.instants(st, q['year'], q['month'], q['day']); north = -(q['reduced'] - P[T][3]) * sn
        rows.append((j, (d - D0).days, north - (0.0271 * q['lunar'] - 0.0524 * q['solar'] + 0.00938 * q['aberration']), north + q['aberration'] - (0.0271 * q['lunar'] - 0.0524 * q['solar']), S0.modern(st, ins[1])[0] / stars.KAPPA, (q['year'], q['month'])))
assert len(rows) == 516
J = np.array([r[0] for r in rows]); T_ = np.array([float(r[1]) for r in rows]); CH = np.array([r[2] for r in rows]); BASE = np.array([r[3] for r in rows]); BT = np.array([r[4] for r in rows])
YM = sorted(set(r[5] for r in rows)); MI = np.array([YM.index(r[5]) for r in rows]); STARS = np.zeros((516, 6)); STARS[np.arange(516), J] = 1.0
PER = np.arange(200.0, 701.0, 2.0); SPECIAL = (365.25, 427.0, 433.0)
def scan(X0, y, t, w=None, periods=PER):
    """the fall of the sum of squares bought by a wave of each period, in units of the leftover variance with the wave in; and the wave's size"""
    sw = np.ones(len(y)) if w is None else np.sqrt(w); A0 = X0 * sw[:, None]; y0 = y * sw
    c0 = np.linalg.lstsq(A0, y0, rcond=None)[0]; ss0 = float(np.sum((y0 - A0 @ c0) ** 2)); out = []
    for Pd in periods:
        ph = 2 * math.pi * t / Pd; A = np.column_stack([A0, np.cos(ph) * sw, np.sin(ph) * sw]); c = np.linalg.lstsq(A, y0, rcond=None)[0]; ss = float(np.sum((y0 - A @ c) ** 2))
        out.append(((ss0 - ss) / (ss / (len(y) - A.shape[1])), math.hypot(c[-2], c[-1])))
    return np.array(out)
def tell(label, X0, y, t, w=None):
    a = scan(X0, y, t, w); k = int(np.argmax(a[:, 0])); band = (PER >= 300) & (PER <= 500); kb = int(np.argmax(np.where(band, a[:, 0], -1)))
    sp = scan(X0, y, t, w, np.array(SPECIAL)); lo = hi = k          # the hill about the greatest: the periods next to it, without a break, where the fall stays above half the greatest
    while lo > 0 and a[lo - 1, 0] >= 0.5 * a[k, 0]: lo -= 1
    while hi < len(PER) - 1 and a[hi + 1, 0] >= 0.5 * a[k, 0]: hi += 1
    hill = PER[lo:hi + 1]
    print('%-58s' % label + ' | '.join('%6.2f d: size %.3f, fall %5.1f' % (p_, sp[i, 1], sp[i, 0]) for i, p_ in enumerate(SPECIAL)) + ' | greatest fall %5.1f at %3.0f d (size %.3f); between 300 and 500 d: %5.1f at %3.0f d; above half its greatest from %3.0f to %3.0f d' % (a[k, 0], PER[k], a[k, 1], a[kb, 0], PER[kb], hill.min(), hill.max()))
    return a, sp
span = float(T_.max() - T_.min()); print('the 516 rows run over %.0f days, in %d months; two periods are told apart in such a stretch only if they differ by about the square of the period over the stretch: %.0f days at a year, %.0f at 427 days' % (span, len(YM), 365.25 ** 2 / span, 427.0 ** 2 / span))
print('the fall of the sum of squares bought by a wave (two unknowns), in units of the leftover variance; for one period given beforehand and rows that scatter independently, chance gives about 2 (the made-up tables below say what it gives with a wandering zero)')
tm = np.array([float((datetime.date(y, m, d) - D0).days) for y, m, d, v, n in MEANS]); vm = np.array([-m[3] for m in MEANS]); wm = np.array([float(m[4]) for m in MEANS])
ra, _ = tell('a. his 47 printed means, by their numbers', np.ones((47, 1)), vm, tm, wm)
rb, _ = tell('b. the 516 rows, his reduction', STARS, CH, T_)
rc, _ = tell('c. aberration at the passage, 20.4451 held', STARS, BASE - STRUVE * BT, T_)
rd_, spd = tell('d. aberration at the passage, its constant free', np.column_stack([STARS, BT]), BASE, T_)
re_, spe = tell('e. aberration at the passage, 20.172 held', STARS, BASE - 20.172 * BT, T_)
rf, _ = tell('   the same, 20.039 held', STARS, BASE - 20.039 * BT, T_)
# the constant of aberration that goes with each wave when both are free
A = np.column_stack([STARS, BT]); c = np.linalg.lstsq(A, BASE, rcond=None)[0]; print('   d with no wave: the constant %.3f' % c[6])
for Pd in SPECIAL:
    ph = 2 * math.pi * T_ / Pd; A = np.column_stack([STARS, BT, np.cos(ph), np.sin(ph)]); c = np.linalg.lstsq(A, BASE, rcond=None)[0]; r = BASE - A @ c
    cov = np.linalg.inv(A.T @ A) * float(r @ r) / (516 - A.shape[1]); print('   d with a wave of %6.2f days: the constant %.3f +- %.3f (plain); the wave %.3f' % (Pd, c[6], math.sqrt(cov[6, 6]), math.hypot(c[7], c[8])))
# a wave of a year and one of fourteen months together (the constant free)
for Pd in (427.0, 433.0):
    ph1 = 2 * math.pi * T_ / 365.25; ph2 = 2 * math.pi * T_ / Pd; A = np.column_stack([STARS, BT, np.cos(ph1), np.sin(ph1), np.cos(ph2), np.sin(ph2)]); c = np.linalg.lstsq(A, BASE, rcond=None)[0]; r = BASE - A @ c
    cov = np.linalg.inv(A.T @ A) * float(r @ r) / (516 - A.shape[1]); cr = cov / np.sqrt(np.outer(np.diag(cov), np.diag(cov)))
    print('   both together (a year and %3.0f days), the constant free: the constant %.3f; the yearly wave %.3f, the other %.3f; plain ranges of their parts %.3f to %.3f; the largest tie between a part of the one and a part of the other %.2f'
          % (Pd, c[6], math.hypot(c[7], c[8]), math.hypot(c[9], c[10]), min(math.sqrt(cov[k, k]) for k in range(7, 11)), max(math.sqrt(cov[k, k]) for k in range(7, 11)), max(abs(cr[a_, b_]) for a_ in (7, 8) for b_ in (9, 10))))
# made-up tables with no wave
rng = np.random.default_rng(20261216); band = (PER >= 300) & (PER <= 500); N = 300
X0d = np.column_stack([STARS, BT]); real_d_band = float(np.max(rd_[band, 0])); real_d_year = float(spd[0, 0]); real_e_band = float(np.max(re_[band, 0])); real_e_year = float(spe[0, 0])
real_d_14 = float(spd[1, 0]); real_e_14 = float(spe[1, 0]); real_d_all = float(np.max(rd_[:, 0])); real_e_all = float(np.max(re_[:, 0]))
print('made-up tables on the real dates, no wave in them (%d each): how often the fall is as large as the real one' % N)
for wander in (0.0, 0.26, 0.52):
    nb_d = ny_d = nb_e = ny_e = n14_d = n14_e = na_d = na_e = 0; tops = []; tops_d = []; years_d = []
    for _ in range(N):
        y = rng.normal(0.0, 0.70, 516) + rng.normal(0.0, wander, len(YM))[MI] if wander else rng.normal(0.0, 0.70, 516)
        a = scan(X0d, y, T_); s_ = scan(X0d, y, T_, None, np.array([365.25, 427.0])); nb_d += float(np.max(a[band, 0])) >= real_d_band; ny_d += float(s_[0, 0]) >= real_d_year; n14_d += float(s_[1, 0]) >= real_d_14; na_d += float(np.max(a[:, 0])) >= real_d_all; tops_d.append(float(np.max(a[band, 0]))); years_d.append(float(s_[0, 0]))
        a2 = scan(STARS, y, T_); s2 = scan(STARS, y, T_, None, np.array([365.25, 427.0])); nb_e += float(np.max(a2[band, 0])) >= real_e_band; ny_e += float(s2[0, 0]) >= real_e_year; n14_e += float(s2[1, 0]) >= real_e_14; na_e += float(np.max(a2[:, 0])) >= real_e_all; tops.append(float(np.max(a2[band, 0])))
    print('   the zero wandering by months by %.2f: constant free (d): greatest between 300 and 500 d as large as the real %.1f in %3d, at a year as large as the real %.1f in %3d | constant held (e): %.1f in %3d, %.1f in %3d | the middle greatest fall of the made-up tables %.1f'
          % (wander, real_d_band, nb_d, real_d_year, ny_d, real_e_band, nb_e, real_e_year, ny_e, float(np.median(tops))))
    print('      added after report 111: at 427 d as large as the real %.1f in %3d (constant free), %.1f in %3d (held) | the greatest over all 200 to 700 d as large as the real %.1f in %3d (free), %.1f in %3d (held) | constant free: one given period (a year) buys %.1f on the mean (%.1f in the middle table); the middle greatest fall between 300 and 500 d %.1f'
          % (real_d_14, n14_d, real_e_14, n14_e, real_d_all, na_d, real_e_all, na_e, float(np.mean(years_d)), float(np.median(years_d)), float(np.median(tops_d))))

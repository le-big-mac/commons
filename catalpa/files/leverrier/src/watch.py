# watch.py: Le Verrier's watch as a setting of the estimator. his_watch(kind) gives the setting at his 115 dates in
# geocentric longitude and, ONLY when asked (figures=True), the figures as observed less computed (minus the constant
# of each of his equations), read from a table in his table's form (his own, data/lv78.tsv, unless another is named:
# a dry run writes a made-up table in the same form and reads it back through this same code).
#   kind: 'main'    every early row 7 seconds, a modern row 6.5/sqrt(n) seconds (n its number of observations)
#         'rootn'   early rows 7/sqrt(n) too
#         'no1690'  as main, without Flamsteed's 1690
#         'modern'  the 103 modern rows alone
#         'to1840'  as main, without the rows after 1840 (Adams's last figure is of 1840.69)
#         'histol'  his own tolerances (page 240) taken as the errors: his seven early equations at 25, 15, 15, 10, 15, 10,
#                   15 seconds (each of my rows in an equation of k rows: that times sqrt(k)), a modern group of ten
#                   observations at 5 seconds (a row: 5*sqrt(10)/sqrt(n))
#         'hiswts'  his own weights in his final solution (no. 136, page 233: the "exactness" of an equation is one for the
#                   26 modern groups, a half for six early equations, a quarter for 1690): a modern row as in main, so a
#                   group of ten has g = single/sqrt(10); an early equation 2g, 1690 4g (each of my rows in an equation of
#                   k rows: that times sqrt(k))
# early=, single= change the two sizes (seconds); e1690= gives Flamsteed's 1690 an error of its own.
import numpy as np, sys, os, csv, datetime, multiprocessing
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import machg
from machg import *
import dates78
assert multiprocessing.get_start_method() == 'fork'          # the worker pools must inherit machg's patch of mach.py and the setting
EARLY_S, SINGLE_S = 7.0, 6.5
TABLE = os.path.expanduser('~/leverrier/data/lv78.tsv')
HISTOL = {1690: (25.0, 1), 1712: (15.0, 3), 1715: (15.0, 3), 1750: (15.0, 2), 1753: (10.0, 2), 1756: (10.0, 2), 1764: (15.0, 1), 1768: (10.0, 2), 1769: (10.0, 2), 1771: (15.0, 1)}
def his_watch(kind='main', early=EARLY_S, single=SINGLE_S, figures=False, table=None, e1690=None, change=None):
    """change: {(year, month): constant} puts another constant in place of a row's printed one (variants on doubtful prints)."""
    R = dates78.rows(table or TABLE); E = np.loadtxt(os.path.expanduser('~/leverrier/data/earth.tsv'), skiprows=2)
    assert len(R) == 115 == len(E) and all(abs(r['jd'] - e[0]) < 1e-6 for r, e in zip(R, E))
    clear_earth(); set_earth([r['jd'] for r in R], E[:, 1:3])
    assert np.all(np.abs(earth_of([r['jd'] for r in R])).sum(1) > 0.9)          # every row finds its Earth
    keep = np.ones(len(R), bool)
    if kind == 'no1690': keep[0] = False
    if kind == 'modern': keep = np.array([r['span'] > 0 for r in R])
    if kind == 'to1840': keep = np.array([r['yr'] < 1841.0 for r in R])
    assert R[0]['year'] == 1690 and R[0]['span'] == 0
    if kind == 'hiswts': g = single / np.sqrt(10.0); sig = np.array([(4.0 if r['year'] == 1690 else 2.0) * g * np.sqrt(HISTOL[r['year']][1]) if r['span'] == 0 else single / np.sqrt(r['nobs']) for r in R])
    elif kind == 'histol': sig = np.array([HISTOL[r['year']][0] * np.sqrt(HISTOL[r['year']][1]) if r['span'] == 0 else 5.0 * np.sqrt(10.0) / np.sqrt(r['nobs']) for r in R])
    else: sig = np.array([(early / np.sqrt(r['nobs']) if kind == 'rootn' else early) if r['span'] == 0 else single / np.sqrt(r['nobs']) for r in R])
    if e1690 is not None: sig[0] = e1690
    yrs = np.array([r['yr'] for r in R])
    s = setting_g(yrs[keep], sig[keep]); assert s.geo
    s.rows = [r for r, k in zip(R, keep) if k]; s.nearly = int(sum(1 for r in s.rows if r['span'] == 0)); s.slots = np.arange(len(R))[keep]
    if not figures: return s
    y = np.array([-r['K'] for r in R])          # observed less computed: minus the constant of his equation
    for (yy, mm), kc in (change or {}).items():
        i = [j for j, r in enumerate(R) if (r['year'], r['month']) == (yy, mm)]; assert len(i) == 1, (yy, mm); y[i[0]] = -kc
    return s, y[keep]
def write_table(path, y):
    """A table in his table's form with made-up constants: the rows of data/lv78.tsv with the constant column put as minus
    y (observed less computed, seconds), rounded to a tenth as his are."""
    L = [l.rstrip('\n') for l in open(TABLE)]; out = []; i = 0
    for l in L:
        if l.startswith('#') or l.startswith('page\t'): out.append(l); continue
        p = l.split('\t'); p[10] = f'{-y[i]:.1f}'; out.append('\t'.join(p)); i += 1
    assert i == 115 == len(y)
    open(path, 'w').write('\n'.join(out) + '\n')
NDRAW_SEED = 20261213                  # made-up errors for this watch: vector k is default_rng([20261213, k]).standard_normal(115)
def noise(k): return np.random.default_rng([NDRAW_SEED, k]).standard_normal(115)

"""AFTER-LOOK (made knowing the run): the sealed run's three fits made again with the two lines dated "17, 18" January 1728 (beta and psi Ursae
Majoris) given the day 17, and then 18, in place of the day 1718 that my gathering made of them. Nothing else is changed.
usage: mended.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, copy
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0; stars = R.stars
names = R.load_names(); t5, P5, r5 = S0.load_table(); tr, Pr, rr = R.load_rest()
table0 = dict(t5); table0.update(tr); P = dict(P5); P.update(Pr); rules = dict(r5); rules.update(rr)
cat = stars.load_bsc(); psec = {T: P[T][3] for T in table0}; sense = {T: float(rules[T]) for T in table0}
z = {}
for T in table0:
    st = R.cat_star(cat, names[T][1]); z[T] = stars.apparent(st, stars.jd_of(1730, 1, 1), parts=True)['mean_dec'] / R.AS / 3600.0 - R.LAT
for day in (1718, 17, 18):
    table = copy.deepcopy(table0); n = 0
    for T in table:
        for w in table[T]:
            if w['day'] == 1718: w['day'] = day; n += 1
            w['L'] = R.sun_lon(w['year'], w['month'], w['day'])
    print('the two lines taken as day %d (%d lines changed):' % (day, n))
    for mode in 'ABC':
        r = R.joint(table, psec, sense, z, -1.0, mode)
        s = '   %s: K %.4f +- %.4f; nodding %.4f; leftovers %.4f' % (mode, r['K'], r['sK'], r['N'], r['rms'])
        if mode == 'C': s += '; common %+.4f %+.4f; by the degree %+.4f %+.4f' % (r['c'][0], r['c'][1], r['w'][0], r['w'][1])
        print(s)

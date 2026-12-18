#!/usr/bin/env python3
"""A jump in the zero of Bradley's sector at the breaking of the plumb-line's wire on 20 March 1728 (old style), which Chandler printed in
1901 (Astronomical Journal no. 513, vol. XXII, pp. 71-75), tried on my typed rows of Busch's Table V.

His table (read on the scan): sixteen stars, the observations of February to April 1728 (old style) "reduced anew", the mean before the break
less the mean after, "expressed in polar distance", weights n1 n2 / (n1 + n2); mean +0.90, probable error 0.11.  Thirteen of his sixteen
stars are in Busch's table with rows on both sides (theta and chi Ursae Majoris and 21 Canum Venaticorum are not in it).

   north    a row's leftover, northward: Busch's "reduced" less the heading's seconds, by the star's sense (as chandler2.py has it)
   C        Chandler's reduction of 1891: Busch's columns with his three factors (+0.00938 aberration, +0.0271 lunar, -0.0524 solar)
   M        today's aberration at the star's passage, today's constant, in place of Busch's column (the nodding as in C)
   D(star)  = mean(north after) - mean(north before) = polar distance before less after, his sign

 1. the window (12 Feb to 11 May 1728 new style; before = up to 31 March, after = from 1 April): D for each star in C and in M, the weighted
    mean, its range from the stars' own scatter, the weighted median; the same with flagged rows left out; his printed figure beside
 2. the means by date (each star's window mean taken off), in polar distance, old-style dates, beside his printed list
 3. the same difference at other dates (the 1st and 16th of each month, Dec 1727 to Dec 1730, 49 days before and 41 after), in M; dates
    whose window holds the real break are marked and not counted; the breaks Chandler tried; the same season in 1729 and 1730
 4. fits with a jump let in (a column that is 1 before 1 April 1728 new style and 0 after; so the coefficient is north before less after,
    and - coefficient is his D):
      (a) the six zenith stars before 15 March 1731, his reduction, a constant for each star and a yearly term: without and with the jump
      (b) the same six, today's aberration at the passage with its size free: without and with the jump
      (c) all 23 stars before 15 March 1731, as (b): without and with the jump; each star left out in turn
usage: step.py check      made-up leftovers on the real dates (a jump planted, and none)
       step.py real       refuses unless the seal holds; writes out/run.out"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, math, random, hashlib, datetime
import numpy as np
HH = os.path.expanduser('~/step1728/')
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0; stars = R.stars
JD = stars.jd_of
BREAK = JD(1728, 4, 1); W0 = JD(1728, 2, 12); W1 = JD(1728, 5, 11); CUT = JD(1731, 3, 15)
NB = BREAK - W0; NA = W1 - BREAK + 1                                   # 49 days before, 41 after (the last day counted)
SIX = ['GD', 'BD', 'S18', 'S03', 'S05', 'S11']
# Chandler's table, Astronomical Journal no. 513 p. 71, read on the scan 16 Dec 2026 (the first star is printed "beta Draconis" and stands
# before alpha Cassiopeiae in the order of right ascension: taken here for beta Cassiopeiae, MY SUPPOSITION; beta Draconis comes again below)
HIS = [('BC', '(printed beta Draconis)', 1.26, 2), ('S02', 'alpha Cas', 1.15, 2), ('S04', 'alpha Per', -0.05, 2), ('S08', 'alpha Aur', -0.32, 3), (None, 'theta UMa', 0.22, 1),
       ('S13', 'beta UMa', 0.81, 3), ('S14', 'psi UMa', 0.88, 3), (None, 'chi UMa', 1.79, 1), ('S15', 'gamma UMa', 2.14, 1), ('S16', 'epsilon UMa', 1.51, 1), (None, '21 CVn', 2.10, 1),
       ('S17', 'zeta UMa', 0.97, 1), ('S18', 'eta UMa', 1.66, 1), ('BD', 'beta Dra', 1.12, 2), ('IH', 'iota Her', 0.99, 2), ('GD', 'gamma Dra', 0.84, 2)]
HISDAYS = [((3, 2), 0.14, 2), ((3, 5), 0.19, 2), ((3, 6), 0.38, 1), ((3, 7), 0.41, 4), ((3, 12), 0.54, 4), ((3, 13), 0.32, 4), ((3, 17), 0.09, 4), ((3, 18), -0.02, 4), ((3, 19), 0.85, 1), ((3, 20), -0.08, 3),
           ((3, 21), -1.09, 7), ((3, 22), -0.57, 5), ((3, 23), -0.42, 3), ((3, 24), -0.57, 6), ((4, 2), -0.81, 3), ((4, 6), -1.45, 6), ((4, 7), -0.65, 8), ((4, 10), -0.78, 1), ((4, 15), -0.97, 2), ((4, 16), -1.42, 8)]
assert abs(sum(d * w for _, _, d, w in HIS) / sum(w for _, _, _, w in HIS) - 0.90) < 0.005            # his printed mean follows from his table


def gather():
    names = R.load_names(); t5, P5, r5 = S0.load_table(); tr, Pr, rr = R.load_rest()
    table = dict(t5); table.update(tr); P = dict(P5); P.update(Pr); rules = dict(r5); rules.update(rr); cat = stars.load_bsc()
    rows = []; odd = []
    for T in sorted(table):
        st = R.cat_star(cat, names[T][1]); sn = float(rules[T])
        for w in table[T]:
            try: datetime.date(w['year'], w['month'], w['day'])
            except ValueError: odd.append((T, w['year'], w['month'], w['day'])); continue
            jd = JD(w['year'], w['month'], w['day']); ins = S0.instants(st, w['year'], w['month'], w['day'])
            north = -(w['reduced'] - P[T][3]) * sn
            rows.append(dict(T=T, jd=jd, L=R.sun_lon(w['year'], w['month'], w['day']), north=north, lun=w['lunar'], sol=w['solar'], ab=w['aberration'],
                             pas=S0.modern(st, ins[1])[0] / stars.KAPPA, flag=w['flag'], ra=st['ra'] if 'ra' in st else None))
    return rows, odd


def reductions(rows):
    for r in rows:
        nod = 0.0271 * r['lun'] - 0.0524 * r['sol']
        r['C'] = r['north'] - nod - 0.00938 * r['ab']
        r['base'] = r['north'] + r['ab'] - nod
        r['M'] = r['base'] - stars.KAPPA * r['pas']


def wmedian(v, w):
    o = sorted(zip(v, w)); tot = sum(w); acc = 0.0
    for x, ww in o:
        acc += ww
        if acc >= tot / 2.0: return x


def window(rows, key, brk=BREAK, nb=NB, na=NA, noflag=False):
    """for each star with rows on both sides: (D, weight, n before, n after); and the weighted mean, its range by the stars' scatter, median"""
    per = {}
    for r in rows:
        if noflag and r['flag']: continue
        if brk - nb <= r['jd'] < brk: per.setdefault(r['T'], ([], []))[0].append(r[key])
        elif brk <= r['jd'] < brk + na: per.setdefault(r['T'], ([], []))[1].append(r[key])
    out = {}
    for T, (b, a) in per.items():
        if b and a: out[T] = (sum(a) / len(a) - sum(b) / len(b), len(a) * len(b) / (len(a) + len(b)), len(b), len(a))
    if not out: return out, None, None, None, 0.0
    W = sum(v[1] for v in out.values()); m = sum(v[0] * v[1] for v in out.values()) / W
    n = len(out); var = sum(v[1] * (v[0] - m) ** 2 for v in out.values()) / W
    se = math.sqrt(var / (n - 1)) if n > 1 else float('nan')
    return out, m, se, wmedian([v[0] for v in out.values()], [v[1] for v in out.values()]), W


def greg(jd):
    a = int(jd + 0.5) + 32044; b = (4 * a + 3) // 146097; c = a - 146097 * b // 4; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153
    return 100 * b + d - 4800 + m // 10, m + 3 - 12 * (m // 10), e - (153 * m + 2) // 5 + 1


def fit(rows, sel, key, free_k, jump, drop=None):
    """constants for the stars, a yearly term (cos, sin of the Sun's longitude, northward), [the aberration's size], [the jump]"""
    rr = [r for r in rows if r['T'] in sel and r['jd'] < CUT and r['T'] != drop]; ts = sorted({r['T'] for r in rr}); n = len(rr)
    cols = len(ts) + 2 + (1 if free_k else 0) + (1 if jump else 0); X = np.zeros((n, cols)); y = np.zeros(n)
    for i, r in enumerate(rr):
        X[i, ts.index(r['T'])] = 1.0; X[i, len(ts)] = math.cos(r['L']); X[i, len(ts) + 1] = math.sin(r['L']); j = len(ts) + 2
        if free_k: X[i, j] = r['pas']; j += 1
        if jump: X[i, j] = 1.0 if r['jd'] < BREAK else 0.0
        y[i] = r[key]
    co = np.linalg.lstsq(X, y, rcond=None)[0]; res = y - X @ co; s2 = float(res @ res) / (n - cols); se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * s2)
    o = dict(n=n, c=co[len(ts)], s=co[len(ts) + 1], sc=se[len(ts)], ss=se[len(ts) + 1], rms=math.sqrt(s2)); j = len(ts) + 2
    if free_k: o['K'] = co[j]; o['sK'] = se[j]; j += 1
    if jump: o['J'] = co[j]; o['sJ'] = se[j]
    return o


def report(rows, out, real):
    p = lambda *a: print(*a, file=out)
    reductions(rows)
    nm = {c: n for c, n, _, _ in HIS if c}
    p('1. THE WINDOW (12 Feb to 11 May 1728 new style; the break between 31 March and 1 April)')
    res = {}
    for key in ('C', 'M'):
        for nf in (False, True):
            per, m, se, med, W = window(rows, key, noflag=nf); res[(key, nf)] = (per, m, se, med, W)
            p('   %s%s: %d stars, weighted mean D %+.3f, range by the stars\' scatter %.3f, weighted median %+.3f, weights\' sum %.1f' % (key, ' (flagged rows left out)' if nf else '', len(per), m, se, med, W))
    perC, perM = res[('C', False)][0], res[('M', False)][0]
    p('   star by star (his D and weight; mine in C; mine in M; rows before, after):')
    close = 0; both = []
    for c, n, d, w in HIS:
        if c is None: p('     %-24s %+.2f  %d   not in Busch\'s table' % (n, d, w)); continue
        if c not in perC: p('     %-24s %+.2f  %d   no rows on both sides' % (n, d, w)); continue
        v = perC[c]; u = perM[c]; ok = abs(v[0] - d) <= 0.40; close += ok; both.append((d, w, v[0], v[1]))
        p('     %-24s %+.2f  %d   C %+.2f (%s)   M %+.2f   weight %.1f   %d, %d' % (n, d, w, v[0], 'within 0.40' if ok else 'NOT within 0.40', u[0], v[1], v[2], v[3]))
    hm = sum(d * w for d, w, _, _ in both) / sum(w for _, w, _, _ in both); mm = sum(x * w for _, _, x, w in both) / sum(w for _, _, _, w in both)
    p('   GATE: %d of %d stars within 0.40 of his figure in C; his weighted mean of these %+.3f, mine %+.3f (apart %.3f)' % (close, len(both), hm, mm, abs(hm - mm)))
    sc = {}
    for key in ('C', 'M'):
        per, m = res[(key, False)][0], res[(key, False)][1]; W = sum(v[1] for v in per.values()); sc[key] = math.sqrt(sum(v[1] * (v[0] - m) ** 2 for v in per.values()) / W)
    p('   the stars\' weighted scatter about their mean: C %.3f, M %.3f' % (sc['C'], sc['M']))
    others = sorted(set(perM) - set(nm))
    if others: p('   stars of Busch\'s table with rows on both sides that are not in his list: %s' % ', '.join('%s %+.2f' % (T, perM[T][0]) for T in others))
    p('2. THE MEANS BY DATE (polar distance, each star\'s window mean taken off; old-style dates; M and C; his printed figure where he has the date)')
    win = [r for r in rows if W0 <= r['jd'] <= W1 and r['T'] in perM]; mean = {}
    for key in ('C', 'M'):
        for T in perM:
            v = [r[key] for r in win if r['T'] == T]; mean[(key, T)] = sum(v) / len(v)
    his = {k: (v, n) for k, v, n in HISDAYS}; days = sorted({r['jd'] for r in win}); bd = {}
    for jd in days:
        rs = [r for r in win if r['jd'] == jd]; vm = [-(r['M'] - mean[('M', r['T'])]) for r in rs]; vc = [-(r['C'] - mean[('C', r['T'])]) for r in rs]; od = greg(jd - 11)[1:]
        bd[jd] = (sum(vm) / len(vm), len(vm)); h = his.get(od)
        p('     %2d %s  M %+.2f  C %+.2f  rows %d %s%s' % (od[1], ('Jan', 'Feb', 'Mar', 'Apr', 'May')[od[0] - 1], sum(vm) / len(vm), sum(vc) / len(vc), len(rs), ('   his %+.2f (%d)' % h) if h else '', '   <- the first day after the break' if jd == BREAK else ''))
    before = [d for d in days if d < BREAK][-4:]; after = [d for d in days if d >= BREAK][:4]
    mb = sum(bd[d][0] * bd[d][1] for d in before) / sum(bd[d][1] for d in before); ma = sum(bd[d][0] * bd[d][1] for d in after) / sum(bd[d][1] for d in after)
    p('   the last four days with rows before the break %+.3f (%d rows), the first four after %+.3f (%d rows): before less after %+.3f' % (mb, sum(bd[d][1] for d in before), ma, sum(bd[d][1] for d in after), mb - ma))
    p('3. THE SAME DIFFERENCE AT OTHER DATES (M; 49 days before, 41 after; weighted over the stars with rows on both sides)')
    real_m, real_W = res[('M', False)][1], res[('M', False)][4]; tried = []; y, mth = 1727, 12
    while (y, mth) <= (1730, 12):
        for d in (1, 16):
            b = JD(y, mth, d); per, m, se, med, W = window(rows, 'M', brk=b, nb=NB, na=NA)
            if per and W >= real_W / 2.0:
                near = BREAK - NA < b < BREAK + NB and b != BREAK
                tried.append((b, m, se, len(per), W, near)); p('     %4d-%02d-%02d  D %+.3f  range %.3f  stars %2d  weight %5.1f%s' % (y, mth, d, m, se, len(per), W, '   (its window holds the real break: not counted)' if near else ('   <- THE BREAK' if b == BREAK else '')))
        mth += 1
        if mth > 12: y += 1; mth = 1
    cnt = [t for t in tried if not t[5] and t[0] != BREAK]; big = [t for t in cnt if abs(t[1]) >= abs(real_m)]
    p('   counted dates %d; with a difference as large as the break\'s (%+.3f): %d; the largest among them %+.3f; their root mean square %.3f' % (len(cnt), real_m, len(big), max(cnt, key=lambda t: abs(t[1]))[1], math.sqrt(sum(t[1] ** 2 for t in cnt) / len(cnt))))
    for lab, (yy, mm_, dd) in (('13 Dec 1727 o.s. (wire broke; he: no effect)', (1727, 12, 25)), ('24 June 1728 o.s. (he: +0.11)', (1728, 7, 6)), ('3 Sept 1728 o.s. (he: +0.25 +- 0.15 for September)', (1728, 9, 15)), ('10 Sept 1728 o.s.', (1728, 9, 22)),
                               ('30 Sept 1729 o.s. (he: +0.05 +- 0.10)', (1729, 10, 12)), ('the same season, 1729', (1729, 4, 1)), ('the same season, 1730', (1730, 4, 1))):
        per, m, se, med, W = window(rows, 'M', brk=JD(yy, mm_, dd), nb=NB, na=NA)
        p('     %-52s %s' % (lab, ('D %+.3f  range %.3f  stars %d  weight %.1f' % (m, se, len(per), W)) if per else 'no star with rows on both sides'))
    p('4. FITS WITH A JUMP LET IN (rows before 15 March 1731; jump = north before 1 April 1728 less after; his D is minus that)')
    allT = sorted({r['T'] for r in rows})
    for lab, sel, key, fk in (('(a) the six, his reduction', SIX, 'C', False), ('(b) the six, today\'s aberration at the passage, its size free', SIX, 'base', True), ('(c) all 23 stars, as (b)', allT, 'base', True)):
        f0 = fit(rows, sel, key, fk, False); f1 = fit(rows, sel, key, fk, True)
        p('   %s: %d rows' % (lab, f0['n']))
        for f, w in ((f0, 'without'), (f1, 'with   ')):
            p('      %s the jump: yearly term %+.3f +- %.3f, %+.3f +- %.3f (size %.3f)%s%s   scatter %.3f' % (w, f['c'], f['sc'], f['s'], f['ss'], math.hypot(f['c'], f['s']), ('   aberration %.3f +- %.3f' % (f['K'], f['sK'])) if fk else '',
                                                                                                                 ('   jump %+.3f +- %.3f (his D: %+.3f)' % (f['J'], f['sJ'], -f['J'])) if 'J' in f else '', f['rms']))
        if sel is allT or len(sel) > 6:
            lo = [(-fit(rows, sel, key, fk, True, drop=T)['J'], T) for T in sel]
            p('      each star left out in turn: his D from %+.3f (%s out) to %+.3f (%s out)' % (min(lo)[0], min(lo)[1], max(lo)[0], max(lo)[1]))
    fa = fit(rows, SIX, 'C', False, False)
    if real: assert abs(fa['c'] - 0.359) < 0.002 and abs(fa['s'] - 0.137) < 0.002, (fa['c'], fa['s'])       # chandler2.py's figure for his reduction comes again
    return res


def made_up(rows, seed, jump):
    rng = random.Random(seed); out = []
    for r in rows:
        q = dict(r); v = rng.gauss(0.0, 0.9) + 0.25 * math.cos(q['L'] - 0.4) + (-jump if q['jd'] < BREAK else 0.0)
        q['north'] = v + q['ab'] * 0.0 + stars.KAPPA * q['pas'] - q['ab'] + (0.0271 * q['lun'] - 0.0524 * q['sol'])     # so that M = v exactly
        out.append(q)
    return out


def seal_ok():
    f = HH + 'sheet/SHA256SUMS'
    if not os.path.exists(f) or not os.path.exists(HH + 'sheet/SEALED'): return False
    for line in open(f):
        h, name = line.split(None, 1); name = name.strip()
        if hashlib.sha256(open(os.path.join(HH, name), 'rb').read()).hexdigest() != h: return False
    return True


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    rows, odd = gather()
    if mode == 'check':
        print('rows %d; rows with a date that is no date, left out: %s' % (len(rows), odd))
        import io
        for jump in (0.9, 0.0):
            ms = []; js = []
            for seed in range(40):
                mu = made_up(rows, 1000 + seed, jump); reductions(mu)
                per, m, se, med, W = window(mu, 'M'); ms.append(m); js.append(-fit(mu, sorted({r['T'] for r in mu}), 'base', True, True)['J'])
            print('made-up leftovers (scatter 0.9, a yearly term of 0.25), a jump of %.1f planted, 40 tables: the window\'s mean D %.3f (spread %.3f); the fit\'s D over all stars %.3f (spread %.3f)' % (jump, np.mean(ms), np.std(ms), np.mean(js), np.std(js)))
            assert abs(np.mean(ms) - jump) < 0.08 and abs(np.mean(js) - jump) < 0.05
        mu = made_up(rows, 77, 0.9); buf = io.StringIO(); report(mu, buf, False); print('the report runs on a made-up table: %d lines' % len(buf.getvalue().splitlines()))
        cnts = []
        for seed in range(40):
            mu = made_up(rows, 5000 + seed, 0.0); reductions(mu); real_m = window(mu, 'M')[1]; W = window(mu, 'M')[4]; n = 0; tot = 0; y, mth = 1727, 12
            while (y, mth) <= (1730, 12):
                for d in (1, 16):
                    b = JD(y, mth, d); per, m, se, med, Wb = window(mu, 'M', brk=b)
                    if per and Wb >= W / 2.0 and not (BREAK - NA < b < BREAK + NB): tot += 1; n += abs(m) >= 0.55
                mth += 1
                if mth > 12: y += 1; mth = 1
            cnts.append((n, tot))
        print('with nothing planted: dates counted %d; tables of 40 in which some other date shows 0.55 or more: %d' % (cnts[0][1], sum(1 for n, t in cnts if n > 0)))
        print('check done')
    elif mode == 'real':
        if not seal_ok(): sys.exit('not sealed')
        with open(HH + 'out/run.out', 'w') as out:
            print('rows %d; rows with a date that is no date, left out: %s' % (len(rows), odd), file=out)
            report(rows, out, True)
        print(open(HH + 'out/run.out').read())
    else: sys.exit(__doc__)


main()

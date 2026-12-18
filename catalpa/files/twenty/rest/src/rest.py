#!/usr/bin/env python3
"""The rest of Busch's Table V (the eighteen other stars), and all 23 stars together: each star's rule, counts, sums and sign by the first
study's sealed program (~/busch/src/sums.py, loaded as a module and not changed); then his own method made again from his LINES over all the
stars, with his signs (A), with the right signs (B), and with two yearly terms he did not have (C).

   one line of Table V:   0 = n + x(star) + y(period) + a i' + b k         n = reduced - P'' as his sums have it (A),
                                                                           n = sense x (reduced - P'') as his equation asks (B, C)
   sense of a star: +1 if its last column is the polar distance's (seconds + sum, or sum - seconds for lines on the other side of the mark),
                    -1 if it is the reading's, growing northward (seconds - sum, or - seconds - sum)
   a = lunar - twice solar (or plus: as the first study's program finds for gamma Draconis);  b = aberration;  K = 20.255 (1 + k);
   the nodding = 8.977 (1 + i')
   C adds, with the signs of a and b (northward displacements):  c1 cos L + c2 sin L  (one yearly term for all stars; L the Sun's longitude)
                                                                 z (w1 cos L + w2 sin L)  (one in proportion to the star's distance z north
                                                                 of the zenith, in degrees, by today's place of the star for 1730)
   Ranges: plain; stars left out one at a time; calendar years (new style) drawn again with all their lines (200 draws).

usage: rest.py check      made-up tables only
       rest.py real       refuses unless the seal holds; writes rest/out/run.out"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, math, random, hashlib, collections
import numpy as np
H0 = os.path.expanduser('~/busch/'); H = H0 + 'rest/'
sys.path.insert(0, os.path.expanduser('~/maskelyne/src')); sys.path.insert(0, H0 + 'src')
import stars
import sums as S0
K0 = S0.K0; NUT0 = 8.977; LAT = 51.0 + 34.5 / 60.0; AS = stars.AS
FIVE = ['GD', 'BD', 'BC', 'IH', 'XD']; AUWERS3 = ['S05', 'S06', 'S09']          # gamma Persei, delta Persei, 18 Camelopardi
DRAWS = 200


def load_names():
    N = {}
    for line in open(H + 'data/names.tsv', encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        c, key, cat = line.rstrip('\n').split('\t'); N[c] = (key, cat)
    return N


def cat_star(cat, name):
    if name.startswith('HR'): f = [s for s in cat if s['hr'] == int(name.split()[1])]
    else: f = stars.find(cat, *name.split())
    assert f, name
    return sorted(f, key=lambda s: s['v'])[0]


def sun_lon(y, m, d):
    jd = stars.jd_of(y, m, d) + 0.5; return stars.sun((jd - 2451545.0) / 36525.0)[0]


def load_rest():
    """the eighteen stars' lines: as the first study's loader gives them, with the form of the last column kept and the rule made a sense (+1, -1, 0)"""
    table = collections.defaultdict(list); P = {}
    for line in open(H + 'data/table5rest.tsv', encoding='utf-8'):
        if line.startswith('# headings:'):
            for part in line[len('# headings:'):].split(';'):
                t = part.split(); P[t[0]] = (int(t[3]), int(t[4].rstrip("'")), t[5], int(t[6].rstrip('"')))
            continue
        if line.startswith('#') or not line.strip(): continue
        c = line.rstrip('\n').split('\t'); form = int(c[15])
        table[c[0]].append(dict(page=int(c[1]), line=int(c[2]), year=int(c[3]), month=int(c[4]), day=int(c[5]), division=float(c[7]), seconds=float(c[8]), precession=float(c[9]), lunar=float(c[10]),
                                solar=float(c[11]), aberration=float(c[12]), sum=float(c[13]), reduced=float(c[14]), form=form, rule=(1 if form > 0 else (-1 if form < 0 else 0)), flag=c[16] if len(c) > 16 else ''))
    rules = {}
    for T in table:
        cnt = collections.Counter(w['rule'] for w in table[T] if w['rule'] != 0); rules[T] = cnt.most_common(1)[0][0]
    return dict(table), P, rules


def load_his(names):
    """his table of sums for all the stars, keyed by my codes (the names matched on letters and figures)"""
    his = {}
    for line in open(H0 + 'data/sums.tsv', encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        c = line.rstrip('\n').split('\t'); nm = ''.join(ch for ch in c[0].lower() if ch.isalnum())
        for T, (key, _) in names.items():
            if nm.startswith(key):
                per = {'i': 1, 'ii': 2, 'iii': 3, 'iv': 4, 'sums': 'Sums'}[c[1].lower().strip('.')]
                his.setdefault(T, {})[per] = dict(zip(S0.Q, [float(x) for x in c[4:14]]))
    for T in his:
        if 'Sums' not in his[T]: his[T]['Sums'] = dict(his[T][min(k for k in his[T])])
    return his


def load_eqs(names):
    eqs = {}
    for line in open(H0 + 'data/eqs.tsv', encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        c = line.rstrip('\n').split('\t'); nm = ''.join(ch for ch in c[0].lower() if ch.isalnum())
        for T, (key, _) in names.items():
            if nm.startswith(key): eqs.setdefault(T, []).append([None if x in ('', '-') else float(x) for x in c[3:9]])
    return eqs


def solve(X, y):
    co, *_ = np.linalg.lstsq(X, y, rcond=None); res = y - X @ co
    s2 = float(res @ res) / max(1, len(y) - X.shape[1]); cov = np.linalg.pinv(X.T @ X) * s2
    return co, np.sqrt(np.maximum(np.diag(cov), 0.0)), res


def joint(table, psec, sense, z, sa, mode, pick=None):
    """his method from the lines over the stars of table. mode 'A': n = reduced - P'' for every star; 'B': n = sense x (reduced - P'');
    'C': B with the two yearly terms. pick: rows drawn again (a dict star -> list of rows). Returns k, i', K, the nodding, their plain ranges,
    the yearly terms (C) and the leftovers' root mean square."""
    names = list(table); ns = len(names); ncol = ns + 3 + 2 + (4 if mode == 'C' else 0); X = []; Y = []
    for j, T in enumerate(names):
        for w in (pick[T] if pick is not None else table[T]):
            n = (w['reduced'] - psec[T]) * (1.0 if mode == 'A' else sense[T]); x = [0.0] * ncol; x[j] = 1.0; p = S0.period(w['year'])
            if p > 1: x[ns + p - 2] = 1.0
            x[ns + 3] = w['lunar'] + sa * 2.0 * w['solar']; x[ns + 4] = w['aberration']
            if mode == 'C':
                c, s = math.cos(w['L']), math.sin(w['L']); x[ns + 5] = c; x[ns + 6] = s; x[ns + 7] = z[T] * c; x[ns + 8] = z[T] * s
            X.append(x); Y.append(-n)
    X = np.array(X); Y = np.array(Y); keep = [c for c in range(ncol) if np.any(X[:, c] != 0)]
    co_, se_, res = solve(X[:, keep], Y); co = np.zeros(ncol); se = np.zeros(ncol); co[keep] = co_; se[keep] = se_
    out = dict(k=co[ns + 4], sk=se[ns + 4], i=co[ns + 3], si=se[ns + 3], K=K0 * (1 + co[ns + 4]), sK=K0 * se[ns + 4], N=NUT0 * (1 + co[ns + 3]), sN=NUT0 * se[ns + 3],
               rms=float(np.sqrt(np.mean(res ** 2))), n=len(Y), y=[co[ns], co[ns + 1], co[ns + 2]], worst=float(np.max(np.abs(res))), beyond=int(np.sum(np.abs(res) > 3 * np.sqrt(np.mean(res ** 2)))))
    if mode == 'C': out.update(c=(co[ns + 5], co[ns + 6]), sc=(se[ns + 5], se[ns + 6]), w=(co[ns + 7], co[ns + 8]), sw=(se[ns + 7], se[ns + 8]))
    return out


def years_again(table, psec, sense, z, sa, mode, rng, draws=None):
    years = sorted({w['year'] for T in table for w in table[T]}); by = {T: collections.defaultdict(list) for T in table}
    for T in table:
        for w in table[T]: by[T][w['year']].append(w)
    Ks = []; Ns = []
    for _ in range(draws or DRAWS):
        dr = [rng.choice(years) for _ in years]; pick = {T: [w for yy in dr for w in by[T].get(yy, [])] for T in table}
        pick = {T: v for T, v in pick.items() if len(v) >= 3}
        if len(pick) < 3: continue
        r = joint({T: table[T] for T in pick}, psec, sense, z, sa, mode, pick); Ks.append(r['K']); Ns.append(r['N'])
    return float(np.std(Ks)), float(np.std(Ns))


def tell(out, nm, table, psec, sense, z, sa, mode, rng, draws=None):
    r = joint(table, psec, sense, z, sa, mode); b = years_again(table, psec, sense, z, sa, mode, rng, draws)
    lo = [joint({U: table[U] for U in table if U != T}, psec, sense, z, sa, mode)['K'] for T in table]
    out('%s (%d lines, %d stars): K %.3f, years drawn again +- %.3f (plain %.3f; stars left out one at a time %.3f to %.3f); the nodding %.3f, years +- %.3f (plain %.3f); the later periods\' steps %+.2f, %+.2f, %+.2f; leftovers %.3f, the largest %.2f, beyond three times %d'
        % (nm, r['n'], len(table), r['K'], b[0], r['sK'], min(lo), max(lo), r['N'], b[1], r['sN'], r['y'][0], r['y'][1], r['y'][2], r['rms'], r['worst'], r['beyond']))
    if mode == 'C':
        size = math.hypot(*r['w']); ssz = math.hypot(*r['sw'])
        out('   the yearly term common to the stars: %+.3f +- %.3f on the cosine, %+.3f +- %.3f on the sine of the Sun\'s longitude; the term by the degree north of the zenith: %+.4f +- %.4f and %+.4f +- %.4f (size %.4f a degree, its plain range %.4f)'
            % (r['c'][0], r['sc'][0], r['c'][1], r['sc'][1], r['w'][0], r['sw'][0], r['w'][1], r['sw'][1], size, ssz))
        r['wsize'] = size; r['wrange'] = ssz
    return r


def census(table, psec, rules, his, sa, which):
    """cells of his table of sums (nine sums in each period whose count is his) against the sums of his lines: (cells, equal to a tenth)"""
    n = eq = 0
    for T in which:
        if T not in his: continue
        m0 = S0.my_sums(table[T], psec[T], sa, False, rules[T]); m1 = S0.my_sums(table[T], psec[T], sa, True, rules[T])
        for i in (1, 2, 3, 4):
            if i not in his[T] or i not in m0 or his[T][i]['m'] != m0[i]['m']: continue
            for q in S0.Q[:9]:
                n += 1; eq += min(abs(his[T][i][q] - m0[i][q]), abs(his[T][i][q] - m1[i][q])) <= 0.10
    return n, eq


MARK_BY_SKY = {'XD': (33, 5)}          # the checker's report 104: xi Draconis's heading "33 0 + 133" is 33 5 - 133 by the sky; the seconds of the heading are used as printed


def guards(out, table, psec4, rules, his, names, cat, order, sa):
    """the guards of the sense (the checker's report 104), star by star, before any line is judged; returns his constant over mine, whether guard (i) holds for all, and his aberration column over today's"""
    psec = {T: psec4[T][3] for T in table}
    out('THE GUARDS OF THE SENSE: (i) the raw seconds (taken with a minus on the lines of the other side of the mark), on his aberration column, a constant for each period and his other columns beside it: -1 for the polar distance\'s sense, +1 for the reading\'s; (ii) by the sky: the star\'s polar distance for 1730 by today\'s place, brought to the instrument\'s arc (less 98.65 seconds and 1.164 a degree north of the zenith: the checker\'s figures), less its heading\'s mark: plus if the star stands south of its mark; (iii) his constant c_b over mine with n = r')
    ratio = {}; guard_ok = True; today_slope = {}
    for T in order:
        rows = table[T]; per = sorted({S0.period(w['year']) for w in rows})
        X = np.array([[1.0 if S0.period(w['year']) == q else 0.0 for q in per] + [w['precession'], w['lunar'], w['solar'], w['aberration']] for w in rows])
        ysec = np.array([w['seconds'] * (-1.0 if abs(w.get('form', w['rule'])) == 2 else 1.0) for w in rows]); ok = np.array([w['rule'] != 0 for w in rows])
        sl = float(np.linalg.lstsq(X[ok], ysec[ok], rcond=None)[0][-1]) if ok.sum() > X.shape[1] + 2 else float('nan')
        st = cat_star(cat, names[T][1]) if T in names else None; sky = float('nan'); zz = float('nan')
        if st is not None:
            dec = stars.apparent(st, stars.jd_of(1730, 1, 1), parts=True)['mean_dec'] / AS; zz = dec / 3600.0 - LAT
            mk = MARK_BY_SKY.get(T, (psec4[T][0], psec4[T][1])); sky = (90.0 * 3600.0 - dec) - 98.65 - 1.164 * zz - (mk[0] * 3600.0 + mk[1] * 60.0)
            mo = [stars.apparent(st, stars.jd_of(w['year'], w['month'], w['day']) + 0.5, parts=True)['aber'] / AS for w in rows]; today_slope[T] = (float(np.dot(mo, [w['aberration'] for w in rows]) / np.dot(mo, mo)), len(rows))
        rt = float('nan')
        if T in his:
            mine = S0.my_sums(rows, psec[T], sa, False, rules[T]); whole = [i for i in (1, 2, 3, 4) if i in his[T] and i in mine and his[T][i]['m'] == mine[i]['m']]
            if whole:
                hw = {i: his[T][i] for i in whole}; hw['Sums'] = {q: sum(his[T][i][q] for i in whole) for q in S0.Q}
                mw = S0.my_sums([w for w in rows if S0.period(w['year']) in whole], psec[T], sa, False, rules[T]); rt = S0.p14(hw)[-1][0] / S0.p14(mw)[-1][0]
        ratio[T] = rt; bad = (sl == sl and sl * rules[T] > 0)
        if bad: guard_ok = False
        n_other = sum(1 for w in rows if abs(w.get('form', w['rule'])) == 2); word2 = '' if sky != sky else (' (agrees)' if sky * rules[T] > 0 else (' (crosses its mark: %d lines on the other side)' % n_other if n_other else ' (AGAINST)'))
        out('   %-4s %-16s sense %+d; (i) %+.3f%s; (ii) by the sky %+7.0f seconds from the mark %d %d\'%s, the heading %s%d; (iii) %+.3f' % (T, names.get(T, ('', T))[1], rules[T], sl, '  AGAINST THE SENSE' if bad else '', sky, mk[0] if sky == sky else psec4[T][0], mk[1] if sky == sky else psec4[T][1], word2, psec4[T][2], psec4[T][3], rt))
    return ratio, guard_ok, today_slope


def report(out, table, psec4, rules, his, eqs, names, rng, draws=None, quiet_stars=False):
    """the whole reckoning; table: all the stars' lines (each with L); psec4: the headings; returns the lines' words and the figures"""
    cat = stars.load_bsc(); psec = {T: psec4[T][3] for T in table}
    S0.NAMES.update({T: tuple(names[T][1].split()) for T in table if T in names and not names[T][1].startswith('HR')})
    order = [T for T in FIVE if T in table] + sorted(T for T in table if T not in FIVE)
    sink = (lambda s='': None) if quiet_stars else out
    word0, info = S0.report(sink, table, psec4, rules, his, None, eqs, cat=cat, order=order)
    sa = -1.0
    for T in order:          # the multiplier the first study's program settled on: read it back from gamma Draconis's sums
        if T == 'GD' and T in his:
            m = {s_: S0.my_sums(table[T], psec[T], s_, False, rules[T])['Sums'] for s_ in (-1.0, 1.0)}
            okm = all(S0.comes_out(m[-1.0][q], his[T]['Sums'][q]) for q in ('a', 'aa')); okp = all(S0.comes_out(m[1.0][q], his[T]['Sums'][q]) for q in ('a', 'aa'))
            sa = 1.0 if (okp and not okm) else -1.0
    out('THE STARS (code, name, lines, the sense of the last column; counts by the table\'s periods; the five coefficient sums; the sign by c_b; K from his printed sums, turned, and by a plain fit of his lines):')
    for T in order:
        i = info.get(T)
        forms = collections.Counter(w.get('form', w['rule']) for w in table[T])
        if i is None: out('   %-4s %-16s %3d lines, sense %+d: no line in his table of sums, or no period whole' % (T, names.get(T, ('', T))[1], len(table[T]), rules[T])); continue
        out('   %-4s %-16s %3d lines, sense %+d (forms %s); counts %s; coefficient sums %s; the sign %s; K %.3f / %.3f / %.3f' % (T, names.get(T, ('', T))[1], len(table[T]), rules[T], dict(forms),
            'come out' if i['okc'] else 'whole periods ' + str(i['whole']), 'come out' if i['coef'] else 'do not all', {1: 'as n = r', -1: 'as n = -r', 0: 'undecided'}[i['sign_n']], i['kp'], i['kt'], i['kf']))
    ratio, guard_ok, today_slope = guards(out, table, psec4, rules, his, names, cat, order, sa)
    R = {'info': info, 'sa': sa, 'ratio': ratio, 'guard': guard_ok}; eighteen = [T for T in order if T not in FIVE]
    if not guard_ok:
        out('STOP: a star\'s raw seconds go against the sense read from its forms. No line is judged.'); return R
    north = [T for T in order if rules[T] < 0]; out('the stars whose last column is the reading\'s, growing northward: ' + ', '.join('%s (%s)' % (T, names.get(T, ('', T))[1]) for T in north))
    R['T1'] = all(T in table and rules[T] < 0 and ratio[T] > 0 for T in AUWERS3)          # by the SIGN of his constant over mine, no band: a ratio that cannot be had fails it
    R['T2'] = not any(rules[T] > 0 and ratio[T] < 0 for T in eighteen)
    R['T3'] = not any(rules[T] < 0 for T in eighteen if T not in AUWERS3)
    R['T4'] = sum(1 for T in eighteen if T in info and info[T]['okc']) >= 16
    nc, ne = census(table, psec, rules, his, sa, eighteen); R['T5'] = nc > 0 and 0.45 <= ne / nc <= 0.75
    out('his sums against the sums of his lines, the eighteen stars: cells %d, equal to a tenth %d (%.2f); the counts come out for %d of %d; his constant over mine is plus (the sign as n = r) in %d of the %d stars that grow northward and minus (as n = -r) in %d of the %d others; it lies between 0.8 and 1.25 either way in %d of the %d'
        % (nc, ne, ne / max(1, nc), sum(1 for T in eighteen if T in info and info[T]['okc']), len(eighteen),
           sum(1 for T in eighteen if rules[T] < 0 and ratio[T] > 0), sum(1 for T in eighteen if rules[T] < 0), sum(1 for T in eighteen if rules[T] > 0 and ratio[T] < 0), sum(1 for T in eighteen if rules[T] > 0), sum(1 for T in eighteen if 0.8 <= abs(ratio[T]) <= 1.25), len(eighteen)))
    z = {}
    for T in table:
        st = cat_star(cat, names[T][1]) if T in names else None
        z[T] = (stars.apparent(st, stars.jd_of(1730, 1, 1), parts=True)['mean_dec'] / AS / 3600.0 - LAT) if st else table[T][0].get('z', 0.0)
    out('the stars\' distances north of the zenith (degrees, today\'s places for 1730): ' + ', '.join('%s %+.2f' % (T, z[T]) for T in order))
    sense = {T: float(rules[T]) for T in table}
    out(); out('ALL THE STARS TOGETHER, his method from his lines (a = lunar %s twice solar):' % ('-' if sa < 0 else '+'))
    A = tell(out, 'A. his signs', table, psec, sense, z, sa, 'A', rng, draws); B = tell(out, 'B. the right signs', table, psec, sense, z, sa, 'B', rng, draws); C = tell(out, 'C. the right signs and two yearly terms', table, psec, sense, z, sa, 'C', rng, draws)
    R.update(A=A, B=B, C=C)
    if today_slope:
        ms = sum(sl_ * n_ for sl_, n_ in today_slope.values()) / sum(n_ for sl_, n_ in today_slope.values())
        out('his aberration column is %.4f of today\'s northward aberration on the lines\' mean (%.4f to %.4f star by star; 20.255 / 20.4955 = %.4f). In today\'s unit, 20.4955 x that x (1 + k):  A %.3f, B %.3f, C %.3f' % (ms, min(v[0] for v in today_slope.values()), max(v[0] for v in today_slope.values()), K0 / stars.KAPPA, stars.KAPPA * ms * (1 + A['k']), stars.KAPPA * ms * (1 + B['k']), stars.KAPPA * ms * (1 + C['k'])))
        R['slope'] = ms
    R['T6'] = abs(A['K'] - 20.137) <= 0.05; R['T7'] = 19.95 <= B['K'] <= 20.20 and 9.25 <= B['N'] <= 9.45; R['T8'] = 20.25 <= C['K'] <= 20.70
    R['T9'] = C['wsize'] > 3 * C['wrange'] and 0.05 <= C['wsize'] <= 0.25
    return R


def words(out, R):
    W = {k: bool(R[k]) for k in ('T1', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'T8', 'T9') if k in R}
    out('THE LINES: ' + '; '.join('%s %s' % (k, 'holds' if v else 'fails') for k, v in W.items()) + '   (%d of %d)' % (sum(W.values()), len(W)))
    return W


def made_up(rng, k_true=0.010, e_true=0.03, yearly=(0.0, 0.0), warm=(0.0, 0.0), n_north=7, slip=True, hour=0.0, wrong=None):
    """23 made-up stars in Table V's form (corrections reckoned at 20.255 and 8.977; the sky's at their (1 + k) and (1 + e)), each with its distance
    from the zenith, n_north of them with a last column that grows northward; a yearly term common to all and one in proportion to the distance from
    the zenith; and the book's sums, made with n = reduced - P'' for every star (slip) or rightly"""
    table = {}; psec = {}; rules = {}; his = {}; zz = {}
    codes = ['GD', 'BD', 'BC', 'IH', 'XD'] + ['S%02d' % i for i in range(1, 19)]; north = set(rng.sample(codes[1:], n_north))
    for T in codes:
        rule = -1 if T in north else 1; z = rng.uniform(-6.0, 6.2) if T != 'GD' else -0.05; ra = rng.uniform(0, 2 * math.pi); c1, c2 = 0.9 * math.cos(ra), 0.9 * math.sin(ra); cross = T in ('S02', 'S06'); step = {1: 0.0, 2: rng.gauss(0, 0.5), 3: rng.gauss(0, 0.5), 4: rng.gauss(0, 0.5)}
        rows = []; nl = rng.choice((40, 60, 100, 200))
        for _ in range(nl):
            t = rng.uniform(1727.7, 1731.0) if rng.random() < 0.7 else rng.uniform(1731.0, 1747.6); y = int(t); L = 2 * math.pi * (t - y) + 4.9
            A = K0 * (c1 * math.cos(L) + c2 * math.sin(L)); lun = 9.0 * math.cos(2 * math.pi * (t - 1727.0) / 18.6 + 0.4 + c1); sol = 0.5 * math.cos(2 * L); pr = 3.0 * (1730.0 - t)
            extra = yearly[0] * math.cos(L) + yearly[1] * math.sin(L) + z * (warm[0] * math.cos(L) + warm[1] * math.sin(L)) + hour * (c1 * math.cos(L) + c2 * math.sin(L)) / 0.9
            north_ = pr + (1 + e_true) * lun + (1 - 2 * e_true) * sol + (1 + k_true) * A + extra + rng.gauss(0, 0.7 + 0.1 * abs(z)) + step[S0.period(y)]
            s_ = pr + lun + sol + A; reading = 120.4 - rule * north_; reduced = reading + rule * s_
            other = cross and rng.random() < 0.2; form = 2 * rule if other else rule
            if wrong == T: reading = 120.4 + rule * north_; reduced = reading + rule * s_          # a star whose reading grows the other way than its form says: the last column swings with twice the corrections, and the fit's leftovers hardly show it
            rows.append(dict(year=y, month=1 + int(12 * (t - y)), day=1 + int(27 * ((12 * (t - y)) % 1)), division=reading * 34 / 33.6213, seconds=(-reading if other else reading), precession=pr, lunar=lun, solar=sol, aberration=A, sum=s_, reduced=reduced, rule=rule, form=form, flag='', L=L, z=z))
        table[T] = rows; psec[T] = (38, 25, '+' if rule > 0 else '-', 120); rules[T] = rule; zz[T] = z
        S = S0.my_sums(rows, 120); his[T] = S if slip or rule > 0 else S0.book(S, turn_n=True)
    return table, psec, rules, his, zz


def check():
    rng = random.Random(1838); bad = 0; lines_ = []
    def out(s=''): print(s); lines_.append(s)
    def say(ok, s):
        nonlocal bad
        out(('ok    ' if ok else 'FAIL  ') + s); bad += (not ok)
    names = {}; quiet = lambda s='': None
    def run(**kw):
        table, psec, rules, his, zz = made_up(rng, **kw)
        return report(quiet, table, psec, rules, his, {}, names, rng, draws=20, quiet_stars=True), rules
    # 1. no yearly terms: B gives the planted constant and nodding, A (the slip's signs) does not; the signs are told
    dB = []; dA = []; dN = []; t1 = 0; t2 = 0
    for _ in range(12):
        R, rules = run(k_true=0.010, e_true=0.03); dB.append(R['B']['K'] - K0 * 1.010); dA.append(R['A']['K'] - K0 * 1.010); dN.append(R['B']['N'] - NUT0 * 1.03); t1 += R['T1'] == all(rules[T] < 0 for T in AUWERS3); t2 += R['T2']
    say(abs(np.mean(dB)) < 0.03 and np.std(dB) < 0.08 and abs(np.mean(dN)) < 0.05, 'twelve made-up books with the slip, no yearly terms: B gives the planted constant (mean departure %+.3f, spread %.3f) and nodding (%+.3f)' % (np.mean(dB), np.std(dB), np.mean(dN)))
    say(abs(np.mean(dA)) > 0.03, 'A, with the slip\'s signs, is off by %+.3f on the mean' % np.mean(dA))
    say(t2 == 12, 'no star with the polar distance\'s sense is told as turned (T2 holds in %d of 12)' % t2)
    # 2. with the yearly terms: C gives them back and the constant; B is pulled
    dC = []; dB = []; cy = []; wy = []; t9 = 0
    for _ in range(12):
        R, rules = run(k_true=0.010, e_true=0.03, yearly=(0.5, 0.4), warm=(0.0, -0.15)); dC.append(R['C']['K'] - K0 * 1.010); dB.append(R['B']['K'] - K0 * 1.010); cy.append(R['C']['c']); wy.append(R['C']['w']); t9 += R['T9']
    cy = np.array(cy); wy = np.array(wy)
    say(abs(np.mean(dC)) < 0.05 and np.std(dC) < 0.12, 'with a yearly term common to the stars (+0.5, +0.4) and one by the degree (0, -0.15): C gives the planted constant (mean departure %+.3f, spread %.3f)' % (np.mean(dC), np.std(dC)))
    say(abs(cy[:, 0].mean() - 0.5) < 0.1 and abs(cy[:, 1].mean() - 0.4) < 0.1 and abs(wy[:, 0].mean()) < 0.03 and abs(wy[:, 1].mean() + 0.15) < 0.03, 'and the two terms themselves: %+.2f, %+.2f and %+.3f, %+.3f a degree' % (cy[:, 0].mean(), cy[:, 1].mean(), wy[:, 0].mean(), wy[:, 1].mean()))
    say(t9 >= 10, 'T9 holds in %d of 12 such books' % t9)
    out('      B in those books, which has no yearly term, departs by %+.3f on the mean (spread %.3f)' % (np.mean(dB), np.std(dB)))
    # 3. nothing yearly: C finds no term by the degree
    t9 = 0; dC = []
    for _ in range(12):
        R, rules = run(k_true=0.010, e_true=0.03); t9 += R['T9']; dC.append(R['C']['K'] - K0 * 1.010)
    say(t9 <= 1, 'with no yearly terms T9 holds in %d of 12 books; C\'s constant departs by %+.3f (spread %.3f): the price of the four unknowns' % (t9, np.mean(dC), np.std(dC)))
    # 4. a book made rightly: no star is told as the slip
    R, rules = run(slip=False)
    say(all(R['info'][T]['sign_n'] == rules[T] for T in R['info'] if R['info'][T]['sign_n'] != 0) and abs(R['A']['K'] - R['B']['K']) > 0.0, 'a book made rightly: every star\'s sign is told as its sense asks')
    dC = []
    for _ in range(6):
        R, rules = run(k_true=0.010, e_true=0.03, hour=0.5); dC.append(R['C']['K'] - K0 * 1.010)
    say(abs(np.mean(dC) - 0.5) < 0.15, 'A TERM THAT GOES WITH THE HOUR OF THE PASSAGE (half a second, in the pattern of each star\'s aberration) IS NOT TAKEN OUT BY C: its constant departs by %+.3f on the mean of six books' % np.mean(dC))
    R, rules = run(wrong='S08')
    say(R['guard'] is False and 'T1' not in R, 'a star whose reading grows the other way than its form says: the guard stops the run and no line is judged')
    out('%d checks failed' % bad if bad else 'ALL CHECKS PASS (no figure of Busch\'s was read)')
    os.makedirs(H + 'out', exist_ok=True); open(H + 'out/check.out', 'w').write('\n'.join(lines_) + '\n')
    return bad


def seal_holds():
    f = H + 'sheet/SHA256SUMS-rest'
    if not os.path.exists(f) or not os.path.exists(H + 'sheet/SEALED-AT'): return False
    for line in open(f):
        h, p = line.split(None, 1); p = p.strip()
        if hashlib.sha256(open(p, 'rb').read()).hexdigest() != h: print('changed since the seal:', p); return False
    return True


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode == 'check': sys.exit(1 if check() else 0)
    if mode == 'real':
        if not seal_holds(): sys.exit('the seal does not hold: no real run')
        os.makedirs(H + 'out', exist_ok=True); fo = open(H + 'out/run.out', 'w')
        def out(s=''): print(s); fo.write(s + '\n'); fo.flush()
        out('The rest of Busch\'s Table V and all 23 stars together; sealed ' + open(H + 'sheet/SEALED-AT').read().strip()); out()
        names = load_names(); t5, P5, r5 = S0.load_table(); tr, Pr, rr = load_rest()
        table = dict(t5); table.update(tr); P = dict(P5); P.update(Pr); rules = dict(r5); rules.update(rr)
        for T in table:
            for w in table[T]: w['L'] = sun_lon(w['year'], w['month'], w['day'])
        fs = open(H + 'out/stars.out', 'w')
        R = report(out, table, P, rules, load_his(names), load_eqs(names), names, random.Random(1869)); out(); words(out, R)
        sys.exit(0)
    sys.exit(__doc__)

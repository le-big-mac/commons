"""agent3, 5 Dec 2026.  The left-over between the daily places of Regiomontanus's Ephemerides and its printed hours
of new and full Moon, counted from FOUR noons of the book alone: no place of the sky comes into it.  For each of
the twenty-four Moons: the book's Sun and Moon at the noon of the day before the printed day, of the printed day
and of the two days after (the two inner noons from the readings agreed before; the two outer ones from
outer-agreed.json).  At each noon the Moon is carried to Nuremberg's sundial noon by the book's two rules (6
minutes of arc added, the little table's minutes taken away) and the Sun is left as it stands; the Moon's distance
from the Sun (or from the point opposite) at the four noons is joined by the one curve of the third degree through
all four; the moment at which that curve passes nought between the inner noons, less the printed hour, is the
four-noon left-over.  Beside it: the same from the two inner noons by a straight line (the book alone), the
two-noon left-over counted through the sky (full.json, new.json), and the four-noon left-over with the Sun carried
to the same moment as the Moon.  An outer row's signs are found from the inner row beside it (the Sun moves about
a degree a day, the Moon eleven to sixteen).
usage: four.py INNER_FULL.json HOURS_FULL.json INNER_NEW.json HOURS_NEW.json OUTER.json FULL.json NEW.json OUT.json"""
import sys, os, json, math, statistics as st
UP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIGNS = 'Ari Tau Gem Can Leo Vir Lib Sco Sag Cap Aqu Pis'.split(); TAB = json.load(open(os.path.join(UP, 'tabella.json'))); NUREMBERG_MOON = 6.0
def wrap(x): return (x + 180.0) % 360.0 - 180.0
def tab_arc(lon_sun):
    k = int(lon_sun // 30) % 12; d = lon_sun % 30.0; a = int(d // 2) * 2; v0, v1 = TAB['rows'][str(a)][k], TAB['rows'][str(a + 2)][k]; return v0 + (v1 - v0) * (d - a) / 2.0
def lon(r, who): return 30.0 * SIGNS.index(r[who + '_sign']) + r[who + '_deg'] + r[who + '_min'] / 60.0
def outer_lon(inner, deg, minute, lo, hi, step):      # the outer place: the sign that puts it between lo and hi degrees before (step -1) or after (step +1) the inner place
    fits = [30.0 * s + deg + minute / 60.0 for s in range(12) if lo <= step * wrap(30.0 * s + deg + minute / 60.0 - inner) <= hi]; assert len(fits) == 1, (inner, deg, minute, fits); return fits[0]
def cubic(E, f):      # the curve of the third degree through (-1, E0), (0, E1), (1, E2), (2, E3)
    x = [-1.0, 0.0, 1.0, 2.0]; s = 0.0
    for i in range(4):
        t = E[i]
        for j in range(4):
            if j != i: t *= (f - x[j]) / (x[i] - x[j])
        s += t
    return s
def root(fun):      # where fun passes nought between 0 and 1 (it rises)
    a, b = 0.0, 1.0; assert fun(a) < 0 < fun(b), (fun(a), fun(b))
    for _ in range(60):
        m = 0.5 * (a + b)
        if fun(m) < 0: a = m
        else: b = m
    return 0.5 * (a + b)
def pairs(path):
    T = json.load(open(path)); rows = T if isinstance(T, list) else T['rows']; return [(rows[k], rows[k + 1]) for k in range(0, len(rows), 2)]
AG = json.load(open(sys.argv[5])); OUTER = {(o['key'], o['which']): o for o in AG['rows']}
APART = {(a['key'], a['which']): dict(zip(('day', 'sun_deg', 'sun_min', 'moon_deg', 'moon_min'), a['mine'])) for a in AG.get('apart', [])}      # a row on which the two readings differ: my reading, used only for the figure told beside the count
TWO = {o['key']: o for p in (sys.argv[6], sys.argv[7]) for o in json.load(open(p))['rows']}; out = []
for inner_path, hours_path in ((sys.argv[1], sys.argv[2]), (sys.argv[3], sys.argv[4])):
    HOURS = {h['key']: h for h in json.load(open(hours_path))['rows']}
    for r1, r2 in pairs(inner_path):
        y, m = [int(v) for v in r1['page'].split('-')]; key = '%04d-%02d-%02d' % (y, m, r1['day']); H = HOURS[key]; target = 180.0 if H['kind'] == 'opposition' else 0.0; printed = 60 * H['hour'] + H['minute']
        b_ok, a_ok = (key, 'before') in OUTER, (key, 'after') in OUTER; b = OUTER[(key, 'before')] if b_ok else APART[(key, 'before')]; a = OUTER[(key, 'after')] if a_ok else APART[(key, 'after')]
        S = [None, lon(r1, 'sun'), lon(r2, 'sun'), None]; M = [None, lon(r1, 'moon'), lon(r2, 'moon'), None]
        S[0] = outer_lon(S[1], b['sun_deg'], b['sun_min'], 0.9, 1.06, -1); S[3] = outer_lon(S[2], a['sun_deg'], a['sun_min'], 0.9, 1.06, +1)
        M[0] = outer_lon(M[1], b['moon_deg'], b['moon_min'], 11.0, 16.0, -1); M[3] = outer_lon(M[2], a['moon_deg'], a['moon_min'], 11.0, 16.0, +1)
        E = [wrap(M[k] + (NUREMBERG_MOON - tab_arc(S[k])) / 60.0 - S[k] - target) for k in range(4)]      # degrees; the Moon by the book's two rules
        sun_day = 60.0 * wrap(S[2] - S[1]); Ec = [wrap(M[k] + (NUREMBERG_MOON - tab_arc(S[k])) / 60.0 - (S[k] + (NUREMBERG_MOON - tab_arc(S[k])) * 2.0 * sun_day / 1440.0 / 60.0) - target) for k in range(4)]      # the Sun carried too: the Moon's minutes of arc are twice as many minutes of time
        f4 = root(lambda f: cubic(E, f)); f2 = -E[1] / (E[2] - E[1]); f4c = root(lambda f: cubic(Ec, f))
        f3a = root(lambda f: E[1] + f * (E[2] - E[0]) / 2.0 + f * f * (E[2] - 2 * E[1] + E[0]) / 2.0); f3b = root(lambda f: cubic([3 * E[1] - 3 * E[2] + E[3], E[1], E[2], E[3]], f))      # by three noons: the earlier three, the later three (a curve of the second degree)
        two = TWO[key]; assert two['printed'] == printed
        out.append({'key': key, 'kind': H['kind'], 'printed': printed, 'from_nearer_noon_h': min(printed, 1440 - printed) / 60.0, 'elongation_deg': E, 'second_differences_arcmin': [60 * (E[2] - 2 * E[1] + E[0]), 60 * (E[3] - 2 * E[2] + E[1])],
                    'left_four': 1440.0 * (f4 if (b_ok and a_ok) else (f3b if a_ok else f3a)) - printed, 'noons_counted': 4 if (b_ok and a_ok) else 3, 'left_four_with_my_reading_of_the_row_apart': 1440.0 * f4 - printed, 'left_line_book': 1440.0 * f2 - printed, 'left_three_earlier': 1440.0 * f3a - printed, 'left_three_later': 1440.0 * f3b - printed, 'left_four_sun_carried': 1440.0 * f4c - printed, 'left_two_sky': two['left_over'],
                    'four_less_two_sky': 1440.0 * (f4 if (b_ok and a_ok) else (f3b if a_ok else f3a)) - printed - two['left_over']})
def summ(rows, k='left_four'):
    L = [o[k] for o in rows]; med = st.median(L); return {'n': len(L), 'mean': st.mean(L), 'se': st.stdev(L) / math.sqrt(len(L)), 'sd': st.stdev(L), 'median': med, 'least': min(L), 'most': max(L), 'above_nought': sum(x > 0 for x in L)}
def line(x, y):
    mx, my = st.mean(x), st.mean(y); sxx = sum((a - mx) ** 2 for a in x); b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sxx; a0 = my - b * mx; res = [c - a0 - b * a for a, c in zip(x, y)]; s = math.sqrt(sum(r * r for r in res) / (len(x) - 2)); return {'slope': b, 'slope_se': s / math.sqrt(sxx), 'at_a_noon': a0, 'midway': a0 + 12 * b}
F = [o for o in out if o['kind'] == 'opposition']; N = [o for o in out if o['kind'] == 'conjunction']; assert len(F) == 12 and len(N) == 12
res = {'rows': out, 'four': summ(out), 'four_full': summ(F), 'four_new': summ(N), 'line_book': summ(out, 'left_line_book'), 'two_sky': summ(out, 'left_two_sky'), 'four_sun_carried': summ(out, 'left_four_sun_carried'),
       'within_3_of_two_sky': sum(abs(o['four_less_two_sky']) <= 3.0 for o in out), 'four_less_two_sky': summ(out, 'four_less_two_sky'),
       'against_distance_from_noon': {'four': line([o['from_nearer_noon_h'] for o in out], [o['left_four'] for o in out]), 'two_sky': line([o['from_nearer_noon_h'] for o in out], [o['left_two_sky'] for o in out]), 'line_book': line([o['from_nearer_noon_h'] for o in out], [o['left_line_book'] for o in out])}}
json.dump(res, open(sys.argv[8], 'w'), indent=1)
hm = lambda x: '%d:%02d' % (int(round(x)) // 60, int(round(x)) % 60)
print('Left-overs in minutes of time: the book\'s daily places (by its two rules) make the new or full Moon so much later than the printed hour')
print('  day         kind         printed | four noons (the book alone) | two noons, a line (the book alone) | two noons through the sky | four less two-through-sky | three noons: earlier, later | four, the Sun carried too')
for o in out: print('  %s  %-11s  %6s  |        %+6.1f               |           %+6.1f                   |        %+6.1f             |        %+6.1f             |     %+6.1f  %+6.1f          |     %+6.1f%s' % (o['key'], o['kind'], hm(o['printed']), o['left_four'], o['left_line_book'], o['left_two_sky'], o['four_less_two_sky'], o['left_three_earlier'], o['left_three_later'], o['left_four_sun_carried'], '' if o['noons_counted'] == 4 else '   counted from three noons (the two readings differ in an outer row); from four with my reading: %+.1f' % o['left_four_with_my_reading_of_the_row_apart']))
for k, t in (('four', 'four noons, all twenty-four'), ('four_full', 'four noons, the twelve full Moons'), ('four_new', 'four noons, the twelve new Moons'), ('two_sky', 'two noons through the sky, all'), ('line_book', 'two noons by a line, the book alone, all'), ('four_sun_carried', 'four noons with the Sun carried too, all')):
    s = res[k]; print('%s: mean %+.1f (%.1f), median %+.1f, spread %.1f, from %+.1f to %+.1f, above nought in %d of %d' % (t, s['mean'], s['se'], s['median'], s['sd'], s['least'], s['most'], s['above_nought'], s['n']))
s = res['four_less_two_sky']; print('four noons less two-through-the-sky: mean %+.1f, spread %.1f, from %+.1f to %+.1f; within 3 minutes in %d of 24' % (s['mean'], s['sd'], s['least'], s['most'], res['within_3_of_two_sky']))
for k, t in (('four', 'four noons'), ('two_sky', 'two noons through the sky'), ('line_book', 'two noons by a line, the book alone')):
    s = res['against_distance_from_noon'][k]; print('a line against the printed hour\'s distance from the nearer noon, %s: slope %+.2f a hour (%.2f), that is %.1f standard errors; %.1f at a noon, %.1f midway' % (t, s['slope'], s['slope_se'], abs(s['slope']) / s['slope_se'], s['at_a_noon'], s['midway']))

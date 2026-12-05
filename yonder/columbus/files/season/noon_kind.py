"""agent3, 5 Dec 2026.  A thing seen after the sealed count: by the book's own daily places the full Moon does not
fall at the book's printed eclipse hour.  "Left over" is the time the two errors make, less what the printed middle
is out by.  (1) With the daily places taken for the sundial's noon at Nuremberg (the sealed count) the left-over
runs from -18 to +21 minutes; if the places are for the noon of equal days, it must fall minute for minute as the
sundial's lead over an evenly running clock rises: a slope of minus one.  (2) With the Moon carried to Nuremberg's
sundial noon by the book's own two rules, the left-over should be nought and should not go with that lead.
Straight lines by least squares, with standard errors.  Not sealed.     usage: noon_kind.py PLACES.json PLACES-BOOK.json OUT.json"""
import sys, json, math
import numpy as np
def line(x, y):
    x = np.array(x); y = np.array(y); n = len(x); b = ((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean()) ** 2).sum(); a = y.mean() - b * x.mean(); res = y - a - b * x; s2 = (res ** 2).sum() / (n - 2)
    return {'n': int(n), 'slope': float(b), 'slope_se': float(math.sqrt(s2 / ((x - x.mean()) ** 2).sum())), 'level': float(a), 'level_se': float(math.sqrt(s2 * (1.0 / n + x.mean() ** 2 / ((x - x.mean()) ** 2).sum()))), 'spread_about_line': float(math.sqrt(s2)), 'spread_before': float(y.std(ddof=1)), 'mean': float(y.mean()), 'mean_se': float(y.std(ddof=1) / math.sqrt(n)), 'least': float(y.min()), 'most': float(y.max()), 'above_nought': int((y > 0).sum())}
P = json.load(open(sys.argv[1])); B = json.load(open(sys.argv[2])); assert P['mode'] == 'apparent' and B['mode'] == 'book'
out = {}
for name, D in (('sundial_noon', P), ('book_rules', B)):
    rows = D['rows']; x = [r['eot'] for r in rows]; y = [r['time_from_errors'] - r['printed_err_middle_sundial'] for r in rows]; out[name] = line(x, y); out[name]['left_over'] = y; out[name]['eot'] = x
rows = B['rows']; y2 = [r['time_from_errors'] - r['printed_err_opposition'] for r in rows]; out['book_rules_like_against_like'] = line([r['eot'] for r in rows], y2); out['book_rules_like_against_like']['left_over'] = y2      # the printed hour held against the sky's full Moon, not the eclipse's middle (the reader of the draft)
out['without_the_six'] = float(np.mean([r['time_from_errors'] - r['printed_err_middle_sundial'] + 6.0 / r['gain'] for r in rows]))
tb = [r['tabella_time'] - r['eot'] for r in B['rows']]; out['tabella_less_modern'] = {'mean': float(np.mean(tb)), 'least': float(min(tb)), 'most': float(max(tb))}
json.dump(out, open(sys.argv[3], 'w'), indent=1)
for name, lab in (('sundial_noon', 'the daily places taken for the sundial\'s noon'), ('book_rules', 'the Moon carried to the sundial\'s noon by the book\'s two rules')):
    v = out[name]; print('%s: left over from %+.1f to %+.1f minutes, mean %+.1f (%.1f), spread %.1f, above nought in %d of %d; against the sundial\'s lead over the clock: slope %+.2f (standard error %.2f), spread about the line %.1f' % (lab, v['least'], v['most'], v['mean'], v['mean_se'], v['spread_before'], v['above_nought'], v['n'], v['slope'], v['slope_se'], v['spread_about_line']))
v = out['book_rules_like_against_like']; print('the same, the printed hour held against the sky\'s full Moon: left over from %+.1f to %+.1f minutes, mean %+.1f (%.1f), spread %.1f, above nought in %d of %d; without the 6 minutes of arc for Nuremberg the mean of the left-over (against the eclipse\'s middle) would be %+.1f' % (v['least'], v['most'], v['mean'], v['mean_se'], v['spread_before'], v['above_nought'], v['n'], out['without_the_six']))
t = out['tabella_less_modern']; print('the book\'s little table, as minutes of time, less today\'s equation of time, at the twelve: mean %+.1f, from %+.1f to %+.1f' % (t['mean'], t['least'], t['most']))

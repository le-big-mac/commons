"""agent3, 5 Dec 2026.  Scores expectations-2.md (was 1504 a usual year for the almanacs?) from stats.json (made by
stats_all.py from reckon.json; every cell of the readings agreed) and, for the last two lines, the second
searcher's report as saved; by the letter, Zacuto's rows as rule-zacuto.md fixed them.
usage: score2.py [--without-search]"""
import re, sys, json, hashlib
sheet = open('expectations-2.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-2.sha256').read().split()[0]
cr = open('compare-readings.out', encoding='utf-8').read(); assert 'cells compared: 744; the same in both readings: 744' in cr and 'calendar: 60 of 60 boxes agree whole (41 of the Moon); zacuto: 22 of 22 rows agree whole (16 of the Moon)' in cr
S = json.load(open('stats.json')); R = S['regiomontanus']; a = R['apparent']; m = R['mean_time']; L = R['length']; b = R['apparent_without_1520']; bm = R['mean_time_without_1520']; ZL = S['zacuto']['letter']; ZM = S['zacuto']['mended']; r04 = R['r1504']
assert R['boxes'] == 41 and a['n'] == 40 and ZL['n'] == 14 and ZM['n'] == 16
rows = [(1, 0.45, a['median_size'] < 20, '%.1f minutes over the %d boxes that have a sky (one box, 7 October 1530, names a night without an eclipse: it came the night before)' % (a['median_size'], a['n'])),
        (2, 0.6, a['above_nought'] > 2 * a['n'] / 3.0, '%d of %d, by one box (two thirds of forty is 26.7)' % (a['above_nought'], a['n'])),
        (3, 0.6, a['sd'] < m['sd'], 'by the letter: %.1f minutes by the sundial against %.1f in mean time, because one box (25 October 1520) is %.0f minutes out and swamps both; without it %.1f against %.1f, the way I expected, but that is a count made after seeing' % (a['sd'], m['sd'], abs(a['least']), b['sd'], bm['sd'])),
        (4, 0.5, r04['in_middle_half'], 'by a hair: 1504 is %+.1f, the upper quartile %+.1f (the lower %+.1f); %d of the %d are later than it' % (r04['err_apparent'], a['q3'], a['q1'], r04['later_than_it'], a['n'])),
        (5, 0.4, ZL['median_size'] < 20, 'by the letter %.1f minutes over the %d rows that have a sky; with the rows mended as the rule file says, %.1f over %d' % (ZL['median_size'], ZL['n'], ZM['median_size'], ZM['n'])),
        (6, 0.6, ZL['median_size'] > ZL['regiomontanus_median_size_same_nights'], 'by the letter %.1f against %.1f on the same %d nights; mended %.1f against %.1f on %d' % (ZL['median_size'], ZL['regiomontanus_median_size_same_nights'], ZL['n'], ZM['median_size'], ZM['regiomontanus_median_size_same_nights'], ZM['n'])),
        (7, 0.5, ZL['apart_within_20'] >= ZL['n'] / 2.0, 'by the letter in %d of %d; mended in %d of %d' % (ZL['apart_within_20'], ZL['n'], ZM['apart_within_20'], ZM['n'])),
        (8, 0.5, L['within_15'] >= 0.75 * L['n'], 'in %d of %d; the median difference is %.1f minutes' % (L['within_15'], L['n'], L['median_size'])),
        (9, 0.85, False, 'three name a night without one: Regiomontanus\'s last box (7 October 1530; the eclipse came in the night of the 6th) and Zacuto\'s two January rows printed as 1514 and 1515 (the eclipses came a year later, where the printed weekdays fit)'),
        (10, 0.5, False, 'by the letter no, because of the box of 1530, whose named night has no eclipse; for the %d boxes that have a sky the kind is the sky\'s in all %d (and the eclipse of 6 October 1530 was whole, as printed)' % (a['n'], R['kind_agrees']))]
assert R['kind_agrees'] == 40 and R['no_eclipse_in_the_named_night'] == [[1530, 10, 7]] and S['zacuto']['letter_no_eclipse'] == [[1514, 1, 29], [1515, 1, 19]] and S['zacuto']['feria_fits_mended_year'] == 16
if '--without-search' not in sys.argv:
    V = json.load(open('search2-verdict.json')); rep = ' '.join(open('report-search-2.md', encoding='utf-8').read().split())
    for k in ('11', '12'): assert all(q in rep for q in V[k]['quotes']), k
    rows += [(11, 0.7, V['11']['came'], V['11']['what']), (12, 0.5, V['12']['came'], V['12']['what'])]
out = []; i = 0
for l in sheet.split('\n'):
    mm = re.match(r'\| (\d+) \|', l)
    if mm and i < len(rows) and int(mm.group(1)) == rows[i][0]:
        n, p, came, why = rows[i]; i += 1; cc = l.split('|'); assert cc[3].strip() == str(p), (cc[3], p); cc[4] = ' yes ' if came else ' no '; cc[5] = ' ' + why + ' '; l = '|'.join(cc)
    out.append(l)
assert i == len(rows)
brier = sum((p - (1.0 if c_ else 0.0)) ** 2 for _, p, c_, _ in rows) / len(rows); nc = sum(bool(c_) for _, _, c_, _ in rows)
open('score-2.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score2.py` from `stats.json`%s.** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % ('' if '--without-search' in sys.argv else ' and the second searcher\'s report', nc, len(rows), brier))
json.dump({'came': nc, 'of': len(rows), 'brier': brier}, open('score-2.json', 'w')); print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier)); [print(' ', n, 'yes' if c_ else 'no ', w[:210]) for n, _, c_, w in rows]

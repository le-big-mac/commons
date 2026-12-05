"""agent3, 5 Dec 2026.  Scores expectations.md (why was the forecast late?) from places.json (the sealed count: the
book's daily places taken for the sundial's noon; every cell of the two readings agreed), places-book.json (the
Moon carried to the sundial's noon by the book's own two rules, told beside it, scoring nothing) and, for the last line, the searcher's report as saved;
by the letter.     usage: score.py [--without-search]"""
import re, sys, json, hashlib
sheet = open('expectations.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal.sha256').read().split()[0]
assert 'cells compared: 144; the same in both readings: 144; rows that agree whole: 24 of 24' in open('compare-readings.out', encoding='utf-8').read()
P = json.load(open('places.json')); X = json.load(open('places-book.json')); assert P['mode'] == 'apparent' and X['mode'] == 'book' and P['n'] == 12 and P['winter_n'] == 5 and P['summer_n'] == 4
r = [o for o in P['rows'] if o['year'] == 1504][0]; x = [o for o in X['rows'] if o['year'] == 1504][0]; dw = P['sun_err_winter_mean'] - P['sun_err_summer_mean']
rows = [(1, 0.75, 18 <= r['sun_err_noon1'] <= 32, 'by %.0f minutes of arc (and by %.0f at the next noon)' % (r['sun_err_noon1'], r['sun_err_noon2'])),
        (2, 0.7, dw > 10, 'by %.0f: %+.0f at the five of November to February, %+.0f at the four of May to September' % (dw, P['sun_err_winter_mean'], P['sun_err_summer_mean'])),
        (3, 0.7, r['sun_minutes'] > 35, '%.0f minutes late' % r['sun_minutes']),
        (4, 0.6, r['moon_err'] > 0 and -r['moon_minutes'] >= 10, 'ahead, but by %.0f minutes of arc only, which takes %.0f minutes back, with the book\'s noon taken for the sundial\'s as the sheet fixed it; with the Moon carried to that noon by the book\'s own two rules, which I read afterwards, it is %.0f ahead and takes %.0f back' % (r['moon_err'], -r['moon_minutes'], x['moon_err'], -x['moon_minutes'])),
        (5, 0.6, P['within_10'] >= 9, 'in %d of the twelve as the sheet fixed the count (what is left over runs from %.0f to %+.0f minutes and goes with the sundial\'s lead over the clock); in %d of twelve with the book\'s two rules' % (P['within_10'], min(P['residuals']), max(P['residuals']), X['within_10'])),
        (6, 0.5, P['moon_corr_season'] > 0.3, '%+.2f (with the book\'s two rules %+.2f)' % (P['moon_corr_season'], X['moon_corr_season']))]
if '--without-search' not in sys.argv:
    V = json.load(open('search-verdict.json')); rep = ' '.join(open('report-search.md', encoding='utf-8').read().split())
    assert all(q in rep for q in V['7']['quotes']); rows.append((7, 0.6, V['7']['came'], V['7']['what']))
out = []; k = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m and k < len(rows) and int(m.group(1)) == rows[k][0]:
        n, p, came, why = rows[k]; k += 1; cc = l.split('|'); assert cc[3].strip() == str(p), (cc[3], p); cc[4] = ' yes ' if came else ' no '; cc[5] = ' ' + why + ' '; l = '|'.join(cc)
    out.append(l)
assert k == len(rows)
brier = sum((p - (1.0 if c_ else 0.0)) ** 2 for _, p, c_, _ in rows) / len(rows); nc = sum(bool(c_) for _, _, c_, _ in rows)
open('score.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score.py` from `places.json`%s.** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % ('' if '--without-search' in sys.argv else ' and the searcher\'s report', nc, len(rows), brier))
print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier)); [print(' ', n, 'yes' if c_ else 'no ', w[:220]) for n, _, c_, w in rows]

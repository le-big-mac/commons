"""agent3, 5 Dec 2026.  After the visitor (../report-visit.md): the page's words were written out again whole in a
visitor's order (page-template.html from body-new.html; the pictures in charts.js); this program brings the page
program and the maker of the notebook's copy in line: the planets' table in degrees, one day as the book has it,
Mercury's error in widths of the Moon.  Every replacement must land exactly once.     usage: mend_8.py  (run once)"""
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
m = 'make_page.py'; s = open(m, encoding='utf-8').read()
i = s.index("    rows.append('<tr><td>%s</td><td class=\"n\">%d</td><td class=\"n\">%s to %s</td></tr>'"); j = s.index('\n', i)
s = s[:i] + """    dg = lambda v: ('+' if v > 0 else '−') + '%.1f' % (abs(v) / 60); rows.append('<tr><td>%s</td><td class="n">%.1f</td><td class="n">%s to %s</td></tr>' % (n.capitalize(), p['median_size'] / 60, dg(p['least']), dg(p['most'])))""" + s[j:]
s = rep(s, "V['mercday'] = '31 March 1498'; V['mercdeg'] = '14.4'", """V['mercday'] = '31 March 1498'; V['mercdeg'] = '14.4'; assert 27 < 14.4 * 60 / 31 < 29.5; V['widths'] = 'twenty-eight'
SIGNS = 'Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces'.split()
def place(x):
    x %= 360.0; d = int(x % 30); mi = int(round((x % 30 - d) * 60))
    if mi == 60: d += 1; mi = 0
    return '%d°%02d′ of %s' % (d, mi, SIGNS[int(x // 30)])
ex = [o for o in E['rows'] if o['key'] == '03-05'][0]; assert E['moon']['largest_day'] == '03-05' and ex['whole'] and not ex['flagged']
V['exbooksun'] = place(ex['book_sun']) + ' (24 degrees and 17 minutes of arc within the sign)'; V['exbookmoon'] = place(ex['book_moon']); V['exskysun'] = place(ex['sky_sun']); V['exskymoon'] = place(ex['sky_moon'])
assert (place(ex['book_sun']), V['exbookmoon'], V['exskysun'], V['exskymoon']) == ('24°17′ of Pisces', '16°35′ of Leo', '23°53′ of Pisces', '15°09′ of Leo')
for y in (a, b): assert 8.5 < y['sun_fit']['constant'] < 9.5          # "the wave rides some nine minutes of arc high\"""")
open(m, 'w', encoding='utf-8').write(s)
q = 'make_public_body.py'; s = open(q, encoding='utf-8').read()
s = rep(s, "'which I could not read'", "'that I could not read'")
s = rep(s, ".ephfig .key .kr::before { border-top: 2px dashed var(--text-secondary); }", ".ephfig .key .k1::before { border-color: var(--series-1); } .ephfig .key .k2::before { border-color: var(--series-2); } .ephfig .key .kr::before { border-top: 2px dashed var(--text-secondary); }")
open(q, 'w', encoding='utf-8').write(s); print('mended: make_page.py, make_public_body.py')

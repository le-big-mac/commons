"""agent3, 5 Dec 2026.  After the first look at a phone's width: shorter titles in the pictures, nought written 0,
the wave's label out of the dots' way, a planets table of three columns.  Every replacement must land exactly once.
usage: mend_1.py  (run once, in this folder)"""
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a, s.count(a)); return s.replace(a, b)
p = 'charts.js'; s = open(p, encoding='utf-8').read()
s = rep(s, "function sgn(v, d) { return (v < 0 ? '−' : '+')", "function sgn(v, d) { return v === 0 ? '0' : (v < 0 ? '−' : '+')")
s = rep(s, "title: year + ': the Moon in the book, less the Moon in the sky (minutes of arc)'", "title: year + ': the book’s Moon less the sky’s'")
i = s.index("txt('the swing found a century later: '"); j = s.index('\n', i); assert s.count("txt('the swing found a century later: '") == 1
s = s[:i] + "txt('the wave: ' + c.twice_a_month.toFixed(1) + '′ each way', {x: f.x(352), y: f.y(-92), 'text-anchor': 'end', class: 'lab'}, f.svg);" + s[j:]
s = rep(s, "title: 'The Sun in the book, less the Sun in the sky (minutes of arc)'", "title: 'The book’s Sun less the sky’s'")
s = rep(s, "txt('Parts in 100 of the Sun’s motion missing from the aspect hours', {x: 0, y: 14, class: 'ttl'}, svg);", "txt('Parts in 100 of the Sun’s motion that are missing', {x: 0, y: 14, class: 'ttl'}, svg);")
open(p, 'w', encoding='utf-8').write(s)
p = 'page-template.html'; t = open(p, encoding='utf-8').read()
t = rep(t, '<tr><th>planet</th><th class="n">on a middling day</th><th class="n">through the year</th><th>worst</th></tr>', '<tr><th>planet</th><th class="n">on a middling day</th><th class="n">through the year</th></tr>')
t = rep(t, "<figcaption>Each dot is one day: how far the book's Moon stood ahead of the sky's (up) or behind it (down), set against the Moon's phase.", "<figcaption>Each dot is one day: how many minutes of arc the book's Moon stood ahead of the sky's (up) or behind it (down), set against the Moon's phase.")
t = rep(t, "<figcaption>The book's Sun less the sky's, day by day through the two years.", "<figcaption>The book's Sun less the sky's in minutes of arc, day by day through the two years.")
open(p, 'w', encoding='utf-8').write(t)
m = 'make_page.py'; s = open(m, encoding='utf-8').read()
i = s.index("    rows.append('<tr><td>%s</td><td class=\"n\">%d</td><td class=\"n\">%s to %s</td><td>%s ("); j = s.index('\n', i)
s = s[:i] + """    rows.append('<tr><td>%s</td><td class="n">%d</td><td class="n">%s to %s</td></tr>' % (n.capitalize(), round(p['median_size']), sg(p['least']), sg(p['most'])))""" + s[j:]
open(m, 'w', encoding='utf-8').write(s); print('mended: charts.js, page-template.html, make_page.py')

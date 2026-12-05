"""agent3, 5 Dec 2026.  After the reader's second look (../report-reader-2.md; my recounts in ../after_reader_2.py
and ../after-reader-2.out): its three new required changes and its five offered ones.  The share of the Sun's
motion that is missing is now counted WITHOUT the hours near midnight for which either noon passes as the nearer
(the count that leans neither way), and the page tells the two other counts beside it.  Whole lines of the
template are replaced, each found by its beginning exactly once; the aspects part of the page program is written
out again whole.     usage: mend_6.py  (run once, in this folder)"""
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
p = 'page-template.html'; L = open(p, encoding='utf-8').read().split('\n')
def line(prefix, new):
    hits = [i for i, l in enumerate(L) if l.startswith(prefix)]; assert len(hits) == 1, (prefix, len(hits)); L[hits[0]] = new
def inline(prefix, a, b):
    hits = [i for i, l in enumerate(L) if l.startswith(prefix)]; assert len(hits) == 1, (prefix, len(hits)); assert L[hits[0]].count(a) == 1, a[:60]; L[hits[0]] = L[hits[0]].replace(a, b)
inline('<p>Take that wave out and a second one shows', 'With it taken out too, @@left2@@ minutes are left.', 'With it taken out too, @@left2@@ minutes of arc are left.')
inline('<p>To find such an hour, the reckoner has to let', '(though up to @@hi93@@ parts in 100 of it are not ruled out)', '(though up to @@hi93@@ of it is not ruled out)')
line('<p><b>Over the six years, @@nasp@@ hours in all', '''<p><b>Over the six years about half of the Sun's motion is missing from these hours: @@share@@ parts in every 100, from none in 1493 to nearly all in 1498.</b> With six years that differ so, the @@share@@ could as well be anything from @@ylo@@ to @@yhi@@, or somewhat wider: six years are few. So the hours are pulled toward the nearer noon by about half of what the shortcut would give, and the whole shortcut fits only 1498, the year in which I first saw it. It is not the book's rule. Half of the Sun's motion left out of every hour, or all of it left out of half the hours; a habit that came and went, more than one hand at work, or an allowance for the Sun made only for hours far from noon, so that the pull stops growing some hours from it: these six years do not tell me which.</p>''')
inline('<p>The hours may hold a second kind of slip.', 'before I wrote anything down;', 'before I had written down what to expect of them;')
inline('<p>The hours may hold a second kind of slip.', 'And two of the seven (printed 6 where the table gives 18) are twelve hours out as well,', 'And two of the seven (printed 6 where the table gives 18), one of them among the two found afterwards, are twelve hours out as well,')
inline('<figcaption>How much of the Sun', "if the year's hours were drawn afresh.</figcaption>", "if the year's hours were drawn afresh. Hours within about an hour of midnight are left out (@@either@@ of @@nasp@@): for them it cannot be told which noon is the nearer.</figcaption>")
line('<tr><th>year</th><th class="n">hours counted</th>', '<tr><th>year</th><th class="n">hours counted</th><th class="n">parts in 100 missing</th><th class="n">by the plain rule</th><th class="n">by the better-fitting noon</th></tr>')
line('<p class="secondary">Leaving the Sun standing would give a rise of 4.5.', '''<p class="secondary">For @@either@@ of the @@nasp@@ hours, those within about an hour of midnight, either noon passes as the nearer, and the count hangs on which is taken. By the plain rule (the noon that the table's own hour is nearer to) the six years together give @@plain@@ parts in 100 (@@plainlo@@ to @@plainhi@@). That is the same thing as the rise of the left-overs with the hours from the nearer noon, taken as a part of the full rise of 4.5 minutes an hour, which is what my sheets were written on; if the shortcut is real, it counts some of those hours from the wrong noon and comes out too low. Taking for each the noon that fits the printed hour better leans toward the shortcut by its making: @@better@@ (@@betterlo@@ to @@betterhi@@). Between the two, @@switched@@ of the @@either@@ hours change sides. Without those hours, which leans neither way, the six years give @@share@@ (@@sharelo@@ to @@sharehi@@): that is the figure the page gives, and the picture's. The ranges are those of nineteen in twenty of 2,000 drawings of the hours with putting back; with whole years drawn instead, the fairer way with six years that differ, the six years' range is @@ylo@@ to @@yhi@@. Without 1498, the year in which I first saw the pattern and which would flatter it, the five other years give @@sharewo@@ (@@sharewolo@@ to @@sharewohi@@), and @@plain5@@ by the plain rule. The six years' shares differ from one common value more than chance alone would make them about once in @@chi6@@ times; without 1498, once in @@chi5@@.</p>''')
inline("<p>That the old tables' Moon lacks the variation", "So the Moon's twice-monthly wave is theirs, not mine.", "So I do not call the Moon's twice-monthly wave mine.")
t = '\n'.join(L)
t = rep(t, "The share of the Sun's motion that is missing is the slope of the first count's left-overs against the difference between the two counts, taken as the middle one of the slopes between all pairs of hours, so that a few wild hours cannot move it. (By least squares over the hours that are within an hour and a half it comes out lower: @@lsall@@ in 100 for the six years, where the page has @@share@@. I chose between the two after seeing both; no sheet fixed this measure.)", "The share of the Sun's motion that is missing is the slope of the first count's left-overs against the difference between the two counts, taken as the middle one of the slopes between all pairs of hours, so that a few wild hours cannot move it, over the hours that stand clear of midnight. I came to this measure in three steps, each after seeing the one before: least squares over the hours within an hour and a half (@@lsall@@ in 100 for the six years); then the middle slope over all the hours, each counted from the noon that fits its printed hour better (@@better@@); then, after the reader of my draft had shown that this leans toward the shortcut, the same without the hours near midnight (@@share@@). No sheet fixed the measure; what my sheets fixed was the rise.")
t = rep(t, "With the wave that runs with the Moon's distance from its perigee put into the fit, they come out at @@tw98b@@ and @@tw93b@@, and @@yr98b@@ and @@yr93b@@.</p>", "With the wave that runs with the Moon's distance from its perigee put into the fit, they come out at @@tw98b@@ and @@tw93b@@, and @@yr98b@@ and @@yr93b@@. Two further waves, of twice the Moon's distance from its node and of twice its distance from perigee, come out at some @@node@@ and @@twoperi@@ minutes of arc in both years when both are in the fit; within one year the two keep nearly in step, so that neither can be trusted without the other, and the page's account leaves them out.</p>")
open(p, 'w', encoding='utf-8').write(t)
m = 'make_page.py'; s = open(m, encoding='utf-8').read()
i = s.index('# ---- the aspect hours'); j = s.index('# ---- the readings')
block = '''# ---- the aspect hours (written out again after the reader's second look: the share is counted without the hours near midnight)
YEARS = ['1489', '1493', '1497', '1498', '1499', '1506']; C = {y: J('map/%s/count.json' % y) for y in YEARS}; TS = J('map/share-ts.json'); A2 = J('after-reader-2.json'); CO = J('map/complement-six.json')
nasp = sum(C[y]['n'] for y in YEARS); assert nasp == 439; V['nasp'] = '439'; pc = lambda v: '%d' % round(100 * v)
na, wona = AR['share_six_without_either_noon'], AR['share_five_without_either_noon']; assert AR['either_noon'] == nasp - na['n'] == 36 and na['n'] == sum(A2[y]['n_without'] for y in YEARS) and AR['switched'] == 17
V['either'] = '36'; V['switched'] = '17'
V['share'], V['sharelo'], V['sharehi'] = pc(na['share']), pc(na['from']), pc(na['to']); assert (V['share'], V['sharelo'], V['sharehi']) == ('53', '38', '67')
V['sharewo'], V['sharewolo'], V['sharewohi'] = pc(wona['share']), pc(wona['from']), pc(wona['to']); by = A2['without_by_years']; V['ylo'], V['yhi'] = pc(by['from']), pc(by['to'])
SH = {y: {'share': A2[y]['without_either_noon'], 'from': A2[y]['without_from'], 'to': A2[y]['without_to'], 'n': A2[y]['n_without']} for y in YEARS}
assert min(YEARS, key=lambda y: SH[y]['share']) == '1493' and max(YEARS, key=lambda y: SH[y]['share']) == '1498'
assert abs(SH['1493']['share']) < 0.1 and SH['1493']['from'] < 0 < SH['1493']['to'] and 0.2 < SH['1493']['to'] < 0.27          # "from none in 1493"; "up to a quarter of it is not ruled out"
assert SH['1498']['share'] > 0.9 and SH['1498']['from'] > 0.5 and SH['1498']['to'] > 1.0          # "nearly all in 1498"; "for most hours or for all"
V['hi93'] = 'a quarter'
for y in ('1489', '1497', '1499', '1506'): assert SH['1493']['share'] < SH[y]['share'] < SH['1498']['share'] and C['1493']['slope'] < C[y]['slope'] < C['1498']['slope'], y          # "they fall in between"
pl, pl5, al = A2['plain_six'], A2['plain_five'], TS['all the years']; assert al['n'] == nasp == pl['n']
V['plain'], V['plainlo'], V['plainhi'] = pc(pl['share']), pc(pl['from']), pc(pl['to']); V['plain5'] = pc(pl5['share']); V['better'], V['betterlo'], V['betterhi'] = pc(al['share']), pc(al['from']), pc(al['to']); V['lsall'] = pc(al['least_squares'])
for y in YEARS: assert abs(A2[y]['plain_rule'] - C[y]['slope'] / 4.5) < 0.03 and abs(A2[y]['as_the_page_had_it'] - TS[y]['share']) < 0.005, y          # the plain rule's share is the rise as a part of the full rise
from scipy.stats import chi2
def odd(ys):
    se = {y: (SH[y]['to'] - SH[y]['from']) / 3.92 for y in ys}; wt = {y: 1 / se[y] ** 2 for y in ys}; mu = sum(wt[y] * SH[y]['share'] for y in ys) / sum(wt.values()); x = sum(((SH[y]['share'] - mu) / se[y]) ** 2 for y in ys); return 1 / chi2.sf(x, len(ys) - 1)
o6, o5 = odd(YEARS), odd([y for y in YEARS if y != '1498']); assert 500 < o6 < 1500 and 40 < o5 < 90, (o6, o5); V['chi6'] = 'a thousand'; V['chi5'] = 'sixty'
assert [tuple(x[:2]) for x in AR['twelve_less_as_well']] == [('1489', '08-05'), ('1493', '09-20')] and all(x[2] == 6.0 and round(x[3]) == 18 for x in AR['twelve_less_as_well'])
c2 = J('map/complement.json'); assert (c2['far'], c2['fits']) == (6, 2) and CO['far'] - c2['far'] == 8 and CO['fits'] - c2['fits'] == 5 and any(r['key'] == '08-05' and r['fits'] for r in c2['years']['1489'])
V['far'] = '%d' % CO['far']; V['fits'] = '%d' % CO['fits']; assert sorted(CO['years']) == YEARS and (CO['far'], CO['fits']) == (14, 7)
fx = [r for y in YEARS for r in CO['years'][y] if r['fits']]; assert any(round(r['printed']) == 3 and round(r['table']) == 21 for r in fx) and any(round(r['printed']) == 14 and round(r['table']) == 10 for r in fx)
sp = lambda v: ('−' if round(100 * v) < 0 else '') + '%d' % abs(round(100 * v))
V['yearrows'] = '\\n'.join('<tr><td>%s</td><td class="n">%d of %d</td><td class="n">%s (%s to %s)</td><td class="n">%s</td><td class="n">%s</td></tr>' % (y, SH[y]['n'], C[y]['n'], sp(SH[y]['share']), sp(SH[y]['from']), sp(SH[y]['to']), sp(A2[y]['plain_rule']), sp(A2[y]['as_the_page_had_it'])) for y in YEARS)
V['yearrows'] += '\\n<tr><td>all six</td><td class="n">%d of %d</td><td class="n">%s (%s to %s)</td><td class="n">%s</td><td class="n">%s</td></tr>' % (na['n'], nasp, sp(na['share']), sp(na['from']), sp(na['to']), sp(pl['share']), sp(al['share']))
M98, M93 = A2['moon_1498'], A2['moon_1493']
for w in (M98, M93): assert round(w['perigee_only']['perigee']) == 16 and w['perigee_only']['sinM'] < -15 and round(w['with_node_and_twice_perigee']['node']) in (6, 7) and round(w['with_node_and_twice_perigee']['twice_perigee']) in (5, 6)
assert (round(M98['perigee_only']['median_left']), round(M93['perigee_only']['median_left'])) == (11, 12); V['left2'] = '11 to 12'; V['peri'] = '16'; V['node'] = '6'; V['twoperi'] = '5'
V['tw98b'] = '%.1f' % M98['perigee_only']['twice_a_month']; V['tw93b'] = '%.1f' % M93['perigee_only']['twice_a_month']; V['yr98b'] = '%.1f' % M98['perigee_only']['yearly']; V['yr93b'] = '%.1f' % M93['perigee_only']['yearly']; assert (V['tw98b'], V['tw93b'], V['yr98b'], V['yr93b']) == ('40.0', '39.9', '10.6', '10.9')
'''
s = s[:i] + block + s[j:]
a = "       'share': [{'label': y, 'share': 100 * SH[y]['share'], 'from': 100 * SH[y]['from'], 'to': 100 * SH[y]['to'], 'n': SH[y]['n']} for y in YEARS] + [{'label': 'all six', 'share': 100 * al['share'], 'from': 100 * al['from'], 'to': 100 * al['to'], 'n': al['n'], 'all': True}]}"
s = rep(s, a, "       'share': [{'label': y, 'share': 100 * SH[y]['share'], 'from': 100 * SH[y]['from'], 'to': 100 * SH[y]['to'], 'n': SH[y]['n']} for y in YEARS] + [{'label': 'all six', 'share': 100 * na['share'], 'from': 100 * na['from'], 'to': 100 * na['to'], 'n': na['n'], 'all': True}]}")
s = rep(s, "print('%s: %d bytes; about %d words with the folds; aspects counted %d; share %s (%s to %s), without 1498 %s' %", "print('%s: %d bytes; about %d words with the folds; aspects read %d; share %s (%s to %s), without 1498 %s' %")
open(m, 'w', encoding='utf-8').write(s)
c = 'charts.js'; s = open(c, encoding='utf-8').read()
s = rep(s, "var x = function (v) { return L + (v + 40) / 175 * (Wd - L - Rt); };", "var x = function (v) { return L + (v + 55) / 190 * (Wd - L - Rt); };")
open(c, 'w', encoding='utf-8').write(s); print('mended: page-template.html, make_page.py, charts.js')

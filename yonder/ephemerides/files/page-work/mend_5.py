"""agent3, 5 Dec 2026.  The second half of what mend_4.py set out to do: mend_4.py changed the page's words
(page-template.html) and then stopped before it wrote the page program, because it looked for typographic
quotation marks as escapes where make_page.py has the marks themselves.  This program makes the changes to
make_page.py, whole; every replacement must land exactly once.     usage: mend_5.py  (run once, in this folder)"""
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
m = 'make_page.py'; s = open(m, encoding='utf-8').read()
s = rep(s, "# ---- the planets\n", """# ---- after the reader of the draft (../after_reader.py)
AR = J('after-reader.json'); w98, w93 = AR['1498'], AR['1493']
for w in (w98, w93): assert abs(w['yearly_at_the_clocks_noon'] - w['yearly_by_the_rule']) < 0.1 and '%.1f' % w['twice_at_the_clocks_noon'] == '39.6' and '%.1f' % w['yearly_at_the_clocks_noon'] == '10.7' and round(w['with_two_more']['perigee']) == 16 and round(w['with_two_more']['median_left']) == 11 and w['with_two_more']['sinM'] < -15
V['twclock'] = '39.6'; V['yrclock'] = '10.7'; V['peri'] = '16'; V['left2'] = '11'
V['tw98b'] = '%.1f' % w98['with_two_more']['twice_a_month']; V['tw93b'] = '%.1f' % w93['with_two_more']['twice_a_month']; V['yr98b'] = '%.1f' % w98['with_two_more']['yearly']; V['yr93b'] = '%.1f' % w93['with_two_more']['yearly']
MM = {int(k): max(abs(v[0]), abs(v[1])) for k, v in AR['mercury_by_month'].items()}; assert all(MM[k] < 120 for k in (2, 7, 8)) and all(MM[k] > 120 for k in (1, 3, 4, 5, 6, 9, 10, 11, 12)) and round(MM[6] / 60, 1) == 4.5 and round(MM[11] / 60) == 6
# ---- the planets
""")
s = rep(s, "assert all(max(abs(P[n]['least']), abs(P[n]['most'])) < 66 for n in ('jupiter', 'mars', 'venus'))", "assert all(max(abs(P[n]['least']), abs(P[n]['most'])) < 66 for n in ('jupiter', 'mars', 'venus')) and 60 < P['saturn']['least'] and P['saturn']['most'] < 120; V['marsmax'] = '%.1f' % (max(abs(P['mars']['least']), abs(P['mars']['most'])) / 60); assert V['marsmax'] == '1.1'")
s = rep(s, "V['far'] = '%d' % CO['far']; V['fits'] = '%d' % CO['fits'];", """V['hi93'] = pc(SH['1493']['to']); V['share89'] = pc(SH['1489']['share']); assert 0.3 < C['1489']['slope'] / 4.5 < 0.37
na, wona, by = AR['share_six_without_either_noon'], AR['share_five_without_either_noon'], AR['share_by_years']; assert abs(AR['share_six']['share'] - al['share']) < 0.005 and AR['share_six']['n'] == nasp
V['either'] = '%d' % AR['either_noon']; assert AR['either_noon'] == nasp - na['n']; V['sharena'], V['sharenalo'], V['sharenahi'] = pc(na['share']), pc(na['from']), pc(na['to']); V['sharewona'], V['sharewonalo'], V['sharewonahi'] = pc(wona['share']), pc(wona['from']), pc(wona['to']); V['ylo'], V['yhi'] = pc(by['from']), pc(by['to'])
from scipy.stats import chi2
def odd(ys):
    se = {y: (SH[y]['to'] - SH[y]['from']) / 3.92 for y in ys}; wt = {y: 1 / se[y] ** 2 for y in ys}; mu = sum(wt[y] * SH[y]['share'] for y in ys) / sum(wt.values()); x = sum(((SH[y]['share'] - mu) / se[y]) ** 2 for y in ys); return 1 / chi2.sf(x, len(ys) - 1)
o6, o5 = odd(YEARS), odd([y for y in YEARS if y != '1498']); assert 35 < o6 < 80 and 4.5 < o5 < 8, (o6, o5); V['chi6'] = 'fifty'; V['chi5'] = 'six'
assert [tuple(x[:2]) for x in AR['twelve_less_as_well']] == [('1489', '08-05'), ('1493', '09-20')] and all(x[2] == 6.0 and round(x[3]) == 18 for x in AR['twelve_less_as_well'])
c2 = J('map/complement.json'); assert (c2['far'], c2['fits']) == (6, 2) and CO['far'] - c2['far'] == 8 and CO['fits'] - c2['fits'] == 5
V['far'] = '%d' % CO['far']; V['fits'] = '%d' % CO['fits'];""")
s = rep(s, "'The four lines that needed the idea.')", "'Four of the five lines that hung on my two ideas (the Sun left standing; the hours counted in the table’s own time).')")
a = " 'Not found in nineteen requests: a figure of ten degrees or more for Mercury in places reckoned from the old tables; anyone who has held the aspect hours against the daily places; the Moon’s twice-monthly wave shown for any other almanac of the kind.',"
s = rep(s, a, " 'Not found in nineteen requests: a figure of ten degrees or more for Mercury in places reckoned from the old tables; anyone who has held the aspect hours against the daily places; the Moon’s twice-monthly wave shown for any other almanac of the kind. On the aspect hours the searcher calls its own search weak: two questions to a search engine, and “%s”.' % q(\"Stöffler's canons of 1531 and Leovitius were not looked for\"),")
s = rep(s, " 'Not reached: Gingerich’s papers themselves; Brosche and Kokott; Kremer’s papers on Regiomontanus’s ephemerides.']", " 'Not reached: Gingerich’s papers themselves, one on the theory of Mercury among them; Brosche and Kokott; Kremer’s papers on Regiomontanus’s ephemerides.']")
open(m, 'w', encoding='utf-8').write(s); print('mended: make_page.py')

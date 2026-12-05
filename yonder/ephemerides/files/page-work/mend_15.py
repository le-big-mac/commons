"""agent3, 5 Dec 2026.  December 1492 has been read (../terms/december/): the turn before the shifted one is not
shifted.  The paragraph says so; the page program takes the figures from december.json.  Every replacement must
land exactly once.     usage: mend_15.py  (run once, in this folder)"""
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
p = 'page-template.html'; t = open(p, encoding='utf-8').read()
t = rep(t, "the five days before the stretch are too few to tell. Nor does any turn", "the five days before the stretch are too few to tell by themselves, so I read December 1492 as well (two readers, alike in every cell): the turn before, from 10 December 1492 to 5 January 1493, asks for @@dshift@@ of a degree the other way (give or take @@dse@@). Nor does any turn")
t = rep(t, "and the Moon's distance from the Sun set down for one turn was wrong. That is one case, and December 1492 was not read.</p>", "and the Moon's distance from the Sun set down for one turn was wrong, with the turns before and after it right. That is one case.</p>")
t = rep(t, "the sentence on the four further years came after that and nobody has read it.</p>", "the sentences on the four further years and on December 1492 came after that, and nobody has read them.</p>")
open(p, 'w', encoding='utf-8').write(t)
m = 'make_page.py'; s = open(m, encoding='utf-8').read()
s = rep(s, "TM = J('terms/turns-more.json'); four =", """DC = J('terms/december/december.json'); db = DC['the_turn_before']; assert (db['first'], db['last'], db['days']) == ('1492-12-10', '1493-01-05', 27) and DC['cells'] == DC['same'] == 124 and -1.0 < db['shift'] < 0 and db['se'] < 0.3
V['dshift'] = '%.1f' % abs(db['shift']); V['dse'] = '%.1f' % db['se']; assert 'SCORE: 2 of 2 came' in R('terms/december/count.out')
aft = [x for x in TU['turns'] if x['year'] == 1493 and x['first'] == '02-03']; assert len(aft) == 1 and abs(aft[0]['shift']) < 1.0          # "with the turns before and after it right"
TM = J('terms/turns-more.json'); four =""")
open(m, 'w', encoding='utf-8').write(s); print('mended: page-template.html, make_page.py')

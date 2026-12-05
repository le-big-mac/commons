"""agent3, 5 Dec 2026.  One sentence more in the paragraph on the shifted turn: the four further years, read on the
days the aspects needed, have no such turn (../terms/turns_more.py, turns-more.json).  Every replacement must land
exactly once.     usage: mend_14.py  (run once, in this folder)"""
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
p = 'page-template.html'; t = open(p, encoding='utf-8').read()
t = rep(t, "the five days before the stretch are too few to tell. So it looks as if", "the five days before the stretch are too few to tell. Nor does any turn of the four further years, where each turn was read on some eleven of its days (@@tmn@@ turns; one of them is spoilt by a misprinted row): the most there is @@tmmax@@ degrees. So it looks as if")
t = rep(t, "the same referee read the first of them and asked for changes, which are made in its words.</p>", "the same referee read the first of them and asked for changes, which are made in its words; the sentence on the four further years came after that and nobody has read it.</p>")
open(p, 'w', encoding='utf-8').write(t)
m = 'make_page.py'; s = open(m, encoding='utf-8').read()
s = rep(s, "SL = J('terms/slips.json')['rows']; st = [x[2] for x in SL", """TM = J('terms/turns-more.json'); four = [x for y in ('1489', '1497', '1499', '1506') for x in TM[y]]; spoilt = [x for x in four if x['se'] > 5]; good = [x for x in four if x['se'] <= 5]
assert len(four) == 53 and len(spoilt) == 1 and spoilt[0]['after'] > 50 and max(abs(x['shift']) for x in good) < 1.4 and 10 < sum(x['days'] for x in four) / len(four) < 12; V['tmn'] = '53'; V['tmmax'] = '%.1f' % max(abs(x['shift']) for x in good)
t93 = [x for x in TM['1493'] if x['first'] == '01-06']; assert len(t93) == 1 and 4.2 < t93[0]['shift'] < 4.8 and all(abs(x['shift']) < 1 for x in TM['1498'])          # the lighter count finds the turn of 1493 again, and none in 1498
SL = J('terms/slips.json')['rows']; st = [x[2] for x in SL""")
open(m, 'w', encoding='utf-8').write(s); print('mended: page-template.html, make_page.py')

"""agent3, 5 Dec 2026.  One more paragraph in the fold on the Moon's waves: where the book strays from its own
theory (January 1493; ../terms/slips.py, months.py, january_fit.py).  Every replacement must land exactly once.
usage: mend_12.py  (run once, in this folder)"""
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
p = 'page-template.html'; t = open(p, encoding='utf-8').read()
a = "<p>None of this is new as theory. Paul Tannery wrote"
t = rep(t, a, """<p>Where the book strays from its theory it mostly does so by a minute or two of arc, but one stretch has a plain shape. Through January 1493 the book's Moon is up to @@jmost@@ minutes of arc from the theory, first ahead of it and then behind. One change sets the whole month right: taking the Moon's distance from the Sun, as that month's reckoning had it, @@jshift@@ degrees too large (give or take @@jse@@). What is left that month then falls from @@jbefore@@ minutes of arc to @@jafter@@. Of the other twenty-three months none asks for a shift of as much as one degree. So it looks as if each month was reckoned from starting figures set down for that month, and one of them, for January 1493, was wrong. This paragraph came after the referee's second look; the same referee has read it.</p>
""" + a)
open(p, 'w', encoding='utf-8').write(t)
m = 'make_page.py'; s = open(m, encoding='utf-8').read()
s = rep(s, "V['qbritton2'] = qt('is equal to only 0;8,52°')", """V['qbritton2'] = qt('is equal to only 0;8,52°')
JF = J('terms/january.json'); jj, nx = JF['january_1493'], JF['next']; assert len(JF['months']) == 24 and abs(nx['shift']) < 1.0 and jj['shift'] > 15 * jj['se']
V['jshift'] = '%.1f' % jj['shift']; V['jse'] = '%.1f' % jj['se']; V['jbefore'] = '%.1f' % jj['before']; V['jafter'] = '%.1f' % jj['after']; V['jmost'] = '%.0f' % jj['most']; assert (V['jshift'], V['jse'], V['jmost']) == ('4.2', '0.2', '15')
SL = J('terms/slips.json')['rows']; jan = [x[2] for x in SL if x[0] == 1493 and x[1][:2] == '01']; assert max(jan[8:16]) > 8 and min(jan[24:30]) < -8 and len(jan) == 31          # "first ahead of it and then behind\"""")
open(m, 'w', encoding='utf-8').write(s); print('mended: page-template.html, make_page.py')

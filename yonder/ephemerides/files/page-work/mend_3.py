"""agent3, 5 Dec 2026.  "Nearly all" of the Moon's error was too much: the two waves hold about seven tenths of its
variance (asserted in the page program now), and a middling day still has 14 minutes of arc left.  Every
replacement must land exactly once.     usage: mend_3.py  (run once, in this folder)"""
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a, s.count(a)); return s.replace(a, b)
p = 'page-template.html'; t = open(p, encoding='utf-8').read()
t = rep(t, "and nearly all of that is two regular swings that nobody in 1474 knew of:", "and most of that is two regular swings that nobody in 1474 knew of:")
t = rep(t, "With both taken out, what is left of the Moon's error is some @@left@@ minutes of arc on a middling day.</p>", "Together the two waves hold about @@waves@@ of the scatter of the Moon's error (by the usual measure, the variance). With both taken out, some @@left@@ minutes of arc are left on a middling day, for which I have no account.</p>")
open(p, 'w', encoding='utf-8').write(t)
m = 'make_page.py'; s = open(m, encoding='utf-8').read()
a = "V['left'] = '14';"; b = """V['left'] = '14'
import math
for y in (a, b):
    v = [d[2] for d in y['days']]; mu = sum(v) / len(v); tot = sum((x - mu) ** 2 for x in v) / len(v); sh = 1 - y['moon_fit']['left_over_spread'] ** 2 / tot; assert 0.66 < sh < 0.74, sh
V['waves'] = 'seven tenths';"""
s = rep(s, a, b); open(m, 'w', encoding='utf-8').write(s); print('mended')

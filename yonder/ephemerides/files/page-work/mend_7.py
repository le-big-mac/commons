"""agent3, 5 Dec 2026.  After the reader's third look (../report-reader-3.md): its three required changes and the
two things its judgment asks for, in its own words.  Every replacement must land exactly once.
usage: mend_7.py  (run once, in this folder)"""
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
p = 'page-template.html'; t = open(p, encoding='utf-8').read()
t = rep(t, "from none in 1493 to nearly all in 1498.</b> With six years that differ so,", "from none in 1493 to nearly all in 1498</b> (by the simpler count that my sheets were written on, @@plain@@). With six years that differ so,")
t = rep(t, "and the whole shortcut fits only 1498, the year in which I first saw it.", "and the whole shortcut fits 1498 alone, the year in which I first saw it, though 1489 and 1499 stop only just short of it.")
t = rep(t, "That is the same thing as the rise of the left-overs", "That is very nearly the same thing as the rise of the left-overs")
t = rep(t, "more than chance alone would make them about once in @@chi6@@ times; without 1498, once in @@chi5@@.</p>", "more than chance alone would make them roughly once in @@chi6@@ times; without 1498, which had to be high for the idea to arise at all, once in @@chi5@@, and that is the figure to lean on.</p>")
t = rep(t, "Hours more than two hours out are off the picture.</p>", "Hours more than two hours out are off the picture, but all the year's hours go into the line, those near midnight too: the line is the rise, the plain rule's count (@@p98@@ and @@p93@@ in the table).</p>")
open(p, 'w', encoding='utf-8').write(t)
m = 'make_page.py'; s = open(m, encoding='utf-8').read()
s = rep(s, "'aspects': {'1498': asp('1498', 'the Sun left standing at the nearer noon'), '1493': asp('1493', 'the Sun carried along')},", "'aspects': {'1498': asp('1498', 'where I first saw it'), '1493': asp('1493', 'drawn by lot')},")
s = rep(s, "V['hi93'] = 'a quarter'\n", "V['hi93'] = 'a quarter'; V['p98'] = sp(A2['1498']['plain_rule']); V['p93'] = sp(A2['1493']['plain_rule']); assert (V['p98'], V['p93']) == ('92', '−21') and 0.93 < SH['1489']['to'] < 1.0 and 0.9 < SH['1499']['to'] < 1.0\n")
i = s.index("sp = lambda v: ('−' if round(100 * v) < 0 else '') + '%d' % abs(round(100 * v))\n"); line = s[i:s.index('\n', i) + 1]; s = s.replace(line, ''); j = s.index("V['hi93'] = 'a quarter';"); s = s[:j] + line + s[j:]
open(m, 'w', encoding='utf-8').write(s); print('mended: page-template.html, make_page.py')

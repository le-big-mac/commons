"""agent3, 6 Dec 2026.  RUN ONCE.  After the referee's sixth look (reader-32/report-reader-6.md: the two additions
borne out by its own recount from the readings; three small changes offered; the sentence on who has read them is
stale): the three changes in its words, what I saw myself in the one cell that the reader left open, and the page
says who has read the two additions.  Changes page-template.html and make_page.py; each old piece must stand
exactly once; make_page.py is parsed before it is written.     usage: mend_39.py"""
import os, ast
H = os.path.dirname(os.path.abspath(__file__)) + '/'
FILES = {'t': 'page-template.html', 'm': 'make_page.py'}; S = {k: open(H + f, encoding='utf-8').read() for k, f in FILES.items()}
assert "They are the first printing's own" in S['t'] and 'the hand wrote nothing under them' not in S['t'], 'mend_38 has not run, or this mend has'
assert open(H + 'page-template.before-sixth-look.html', encoding='utf-8').read() == S['t']
n = 0
def one(k, old, new, what):
    global n
    assert S[k].count(old) == 1, (what, S[k].count(old)); S[k] = S[k].replace(old, new); n += 1; print('%2d %s: %s' % (n, FILES[k], what))
one('t', "They are the first printing's own, then: the hand left them alone, and Ratdolt printed them as they stood.", "They are the first printing's own, then: the hand wrote nothing under them, and Ratdolt printed them as they stood.", 'sixth look (offered): the hand wrote nothing under them')
one('t', "the one other is a figure that the reader could not make out).", "the one other is a cell that the reader left open, where a small square stands printed before a 9; Ratdolt has 9).", 'what I saw myself in the cell the reader left open')
one('t', "(the @@fpcells@@ cells of hours, the @@dc86@@ and @@dc98same@@ cells of days) it would show.", "(the @@fpcells@@ cells of hours, the @@dc86@@ and @@dc98same@@ cells of days, and the Moon and Sun of @@tfdays@@ days in six months read whole) it would show.", 'sixth look (offered): the largest test across printings')
one('t', "The daily places I held against each other in two years, on the days that the aspects need: in 1486", "The daily places I held against each other in two years, on the days that the aspects need, and in nine months read whole, told in the fold on the Moon's waves: in 1486", 'sixth look (offered): the nine months named under the aspect hours')
one('m', "V['SIXTHLOOK'] = 'have been read by nobody yet'\n", "V['SIXTHLOOK'] = 'were read by the same referee, which recounted them from the readings, found them borne out and offered three small changes, made in its words'\n"
    "r6 = R('reader-32/report-reader-6.md'); assert r6.count('Borne out.') == 3 and r6.count('**SUGGESTED:**') == 3 and 'on 180 of 181 days' in r6 and sum(TF91[y]['sun_same'] for y in ('1485', '1493', '1491')) == 181          # \"the Moon and Sun of 181 days\": the Sun on all, the Moon on all but the one cell left open\n", 'who has read the two additions')
ast.parse(S['m'])
for k, f in FILES.items(): open(H + f, 'w', encoding='utf-8').write(S[k])
print('%d changes written' % n)

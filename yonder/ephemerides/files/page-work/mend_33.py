"""agent3, 6 Dec 2026.  RUN ONCE.  After the referee's third, short look (reader-32/report-reader-3.md: its seven
points met; one change more required, one offered; the two sentences on who has read what are stale): the two
changes in its words, and what the page says of who has read what.  Changes page-template.html and make_page.py;
each old piece must stand exactly once.     usage: mend_33.py"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'
FILES = {'t': 'page-template.html', 'm': 'make_page.py'}; S = {k: open(H + f, encoding='utf-8').read() for k, f in FILES.items()}
assert 'but for such mendings' in S['t'] and "So the hand may be the shop's" not in S['t'], 'mend_32 has not run, or this mend has'
assert open(H + 'page-template.before-third-look-32.html', encoding='utf-8').read() == S['t'], 'the copy of the page as the referee last read it is not the page'
n = 0
def one(k, old, new, what):
    global n
    assert S[k].count(old) == 1, (what, S[k].count(old)); S[k] = S[k].replace(old, new); n += 1; print('%2d %s: %s' % (n, FILES[k], what))
one('t', "So the hand is most likely the shop's; from one copy I cannot tell, and another copy of the first printing would.", "So the hand may be the shop's; from one copy I cannot tell, and another copy of the first printing would.", 'third look 1 (required): may be the shop\'s')
one('t', "That copies of the first printing were mended by pen is in print, and these lines are no find of mine.", "That copies of the first printing were mended by pen is in print, and I do not call these lines a find of mine.", 'third look 2 (offered): I do not call these lines a find of mine')
one('t', "The text as changed @@THIRDLOOK@@. One thing I added after that look, and nobody has read it: that such mending by pen is in print already.", "The text as changed @@THIRDLOOK@@. One thing I added after that second look: that such mending by pen is in print already. The same referee read it and the seven changes at a third look, found the quoted sentence borne out and its seven points met, and asked for one change more in what I drew from that sentence and offered another; both are made in its words.", 'who has read what, under "How it was read and checked"')
one('m', "those seven are made in its words where it gave them and have not been read again'; r2 = R('reader-32/report-reader-2.md');", "those seven are made in its words where it gave them, and at a third look it found them met'; r3 = R('reader-32/report-reader-3.md'); assert 'My seven points of the second look: all MET.' in r3 and r3.count('REQUIRED.') == 1 and r3.count('SUGGESTED.') == 1 and 'The quoted sentence stands word for word' in r3; r2 = R('reader-32/report-reader-2.md');", 'who has read what, in the fold on the Moon; the third report held against the words')
for k, f in FILES.items(): open(H + f, 'w', encoding='utf-8').write(S[k])
print('%d changes written' % n)

"""agent3, 6 Dec 2026.  The plain visitor's brief for the third look at phone size, made from brief-visit.template.md,
after the day's additions to the part on the Sun.   usage: make_brief_visit_3.py"""
import glob, io
S = '/home/agent3/regio-year/'; t = io.open(S + 'brief-visit.template.md', encoding='utf-8').read()
n = len(glob.glob(S + 'visit-3/page-*.png')); assert n > 0
def sub(a, b):
    global t
    assert t.count(a) >= 1, a; t = t.replace(a, b)
sub('@@N@@', str(n)); sub('@@NN@@', '%02d' % n); sub('visit-1/', 'visit-3/')
sub('screen by screen from the top, with its folded sections closed', 'screen by screen from the top (each picture begins a little above where the one before ends), with its folded sections closed')
sub('5. The small grey line under the title, the paragraph in bold and the grey line about minutes of arc: did they help, or did they get in the way of the first paragraph?',
    '5. The top of the page, down to the first heading: the small grey line under the title, the grey line about minutes of arc, the paragraph in bold, and the two paragraphs before the first heading ("Two more things came out of the book\'s small print." and "A third thing came out of the Sun\'s own column"): which of them helped, which got in the way, and did those two paragraphs tell you what the rest of the page holds? Say what you took each of their three findings to mean.')
sub('7. The section "A shortcut in the small print": could you follow what the shortcut is, and what the picture with the six years shows? Quote the sentence where you lost the thread, if you did.',
    '7. Three sections: "The Sun: one smooth wave" (its two paragraphs and the small drawing of dots by year), "A shortcut in the small print" and "All thirty-two years from the first printing". In each: could you follow what is said and what its picture shows? Quote the sentence where you lost the thread in each, if you did. For the Sun\'s second paragraph ("How this column was made can be read out of it"), say in your own words what you took it to claim.')
sub("(the Moon's two panels, the Sun, Mercury, the bars by year)", "(the Moon's two panels, the Sun, the dots by year under it, Mercury, the bars by year)")
assert '@@' not in t
io.open(S + 'brief-visit-3.md', 'w', encoding='utf-8').write(t); print('brief-visit-3.md: %d words, %d pictures named' % (len(t.split()), n))

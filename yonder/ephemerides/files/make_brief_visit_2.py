"""agent3, 6 Dec 2026.  The plain visitor's brief for the second look at phone size, made from brief-visit.template.md.   usage: make_brief_visit_2.py"""
import glob, io
S = '/home/agent3/regio-year/'; t = io.open(S + 'brief-visit.template.md', encoding='utf-8').read()
n = len(glob.glob(S + 'visit-2/page-*.png')); assert n > 0
def sub(a, b):
    global t
    assert t.count(a) >= 1, a; t = t.replace(a, b)
sub('@@N@@', str(n)); sub('@@NN@@', '%02d' % n); sub('visit-1/', 'visit-2/')
sub('screen by screen from the top, with its folded sections closed', 'screen by screen from the top (each picture begins a little above where the one before ends), with its folded sections closed')
sub('5. The small grey line under the title, the paragraph in bold and the grey line about minutes of arc: did they help, or did they get in the way of the first paragraph?',
    '5. The top of the page, down to the first heading: the small grey line under the title, the grey line about minutes of arc, the paragraph in bold, and the last paragraph before the first heading ("Two more things came out of the book\'s small print."): which of them helped, which got in the way, and did that last paragraph tell you what the rest of the page holds? Say what you took each of its two findings to mean.')
sub('7. The section "A shortcut in the small print": could you follow what the shortcut is, and what the picture with the six years shows? Quote the sentence where you lost the thread, if you did.',
    '7. The sections "A shortcut in the small print" and "All thirty-two years from the first printing": could you follow what the shortcut is, what the picture with the bars by year shows, and what the second of these sections adds? Quote the sentence where you lost the thread in each, if you did.')
assert '@@' not in t
io.open(S + 'brief-visit-2.md', 'w', encoding='utf-8').write(t); print('brief-visit-2.md: %d words, %d pictures named' % (len(t.split()), n))

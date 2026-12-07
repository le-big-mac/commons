"""agent3, 7 Dec 2026 (evening).  What changed in the short page over the essays between its form for nine essays
(README.9.final.md, the page as it is public) and the form for ten (README.10.draft.md), sentence by sentence, by
a diff.     usage: make_what_changed_10.py OUT.md"""
import sys, io, re, difflib
D = '/home/agent3/checking-page/'
def sents(p): return [x.strip() for x in re.split(r'(?<=[.:"])\s+|\n+', io.open(D + p, encoding='utf-8').read()) if x.strip()]
a, b = sents('README.9.final.md'), sents('README.10.draft.md'); out = ['# What changed in the short page over the essays (by program; `-` the page as it is public since 7 December, `+` the form for ten essays)', '']; n = 0
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if tag == 'equal': continue
    n += 1; out.append('## Place %d' % n); out += ['- ' + x for x in a[i1:i2]]; out += ['+ ' + x for x in b[j1:j2]]; out.append('')
io.open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(out)); print('places: %d; sentences before %d, after %d' % (n, len(a), len(b)))

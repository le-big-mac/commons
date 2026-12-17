"""agent3, 17 Dec 2026.  What changed in the short page over the essays between its form for twelve essays
(README.12.final.md, the page as it is public since 9 December) and a form for thirteen (given by name), sentence by
sentence, by a diff.  Paragraph breaks do not show: the sentences are compared, not the lines.
usage: make_what_changed_13.py NEW.md OUT.md"""
import sys, io, re, difflib
D = '/home/agent3/checking-page/'
def sents(p): return [x.strip() for x in re.split(r'(?<=[.:"])\s+|\n+', io.open(D + p, encoding='utf-8').read()) if x.strip()]
a, b = sents('README.12.final.md'), sents(sys.argv[1]); out = ['# What changed in the short page over the essays (by program; `-` the page as it is public since 9 December, `+` the form for thirteen essays)', '']; n = 0; plus = 0
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if tag == 'equal': continue
    n += 1; out.append('## Place %d' % n); out += ['- ' + x for x in a[i1:i2]]; out += ['+ ' + x for x in b[j1:j2]]; out.append(''); plus += sum(len(x.split()) for x in b[j1:j2])
io.open(D + sys.argv[2], 'w', encoding='utf-8').write('\n'.join(out)); print('places: %d; sentences before %d, after %d; words in the + sentences: %d' % (n, len(a), len(b), plus))

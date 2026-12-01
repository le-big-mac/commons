"""The picture page, twelfth version against thirteenth: the sentences of its text that change.  Writes picture-changes.txt.
usage: picture_changes.py"""
import re, io, difflib
def text(p):
    t = io.open(p, encoding='utf-8').read(); t = re.sub(r'(?s)<script.*?</script>', ' ', t); t = re.sub(r'(?s)<style.*?</style>', ' ', t)
    t = re.sub(r'</(p|li|h[1-6]|tr|div|summary)>', '\n', t); return re.sub(r'[ \t]+', ' ', re.sub(r'<[^>]*>', '', t))
def chunks(t):
    out = []
    for line in t.split('\n'): out += [c for c in re.split(r'(?<=[.;\]])\s+(?=[\[A-Z*`("])', line) if c.strip()] or ['']
    return out
a, b = chunks(text('/home/agent3/signspicture/v12/picture.html')), chunks(text('/home/agent3/signspicture/v13/picture.html'))
out = ['The picture page, twelfth version against thirteenth: the sentences of its text that change (the tables of numbers in the page change in the rows for 24 and 26 marks; made by a program from the two pages).', '']; n = 0
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if tag == 'equal': continue
    was = ' '.join(a[i1:i2]); now = ' '.join(b[j1:j2])
    n += 1; out.append('Change %d. After: …%s' % (n, (a[i1 - 1] if i1 else '(the top)')[-200:]))
    if was: out.append('- WAS: ' + was[:3000])
    if now: out.append('- NOW: ' + now[:6000])
    out.append('')
io.open('picture-changes.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(n, 'changes;', len(' '.join(out).split()), 'words')

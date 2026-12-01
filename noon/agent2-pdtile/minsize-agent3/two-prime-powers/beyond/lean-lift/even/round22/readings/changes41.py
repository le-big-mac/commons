"""What the candidates change in the four pages as posted, chunk by chunk (a chunk is a sentence or a bracket), with the
chunk before each change for its place.  The new section itself is left out of the note's list (it is
section-41.built.md.txt).  Also the picture page's text, tenth version against eleventh.  Writes changes41.md.
usage: changes41.py"""
import difflib, os, re
H = os.path.expanduser
def chunks(t):
    out = []
    for line in t.split('\n'):
        out += [c for c in re.split(r'(?<=[.;\]])\s+(?=[\[A-Z*`("])', line) if c.strip()] or ['']
    return out
def listing(name, old, new):
    a, b = chunks(old), chunks(new); sm = difflib.SequenceMatcher(None, a, b, autojunk=False); res = ['## ' + name, '']; n = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': continue
        n += 1
        res.append('**Change %d.** After: …%s' % (n, (a[i1 - 1] if i1 else '(the top)')[-260:]))
        if i2 > i1: res.append('- WAS: ' + ' '.join(a[i1:i2]))
        if j2 > j1: res.append('- NOW: ' + ' '.join(b[j1:j2]))
        res.append('')
    res.insert(1, '%d changes.' % n)
    return res
out = ['# What round sec41 changes on the pages (made by changes41.py; marks such as @@NOW@@ are filled at posting)', '']
note_old = open(H('~/pq2/rule/beyond-up-sets.md'), encoding='utf-8').read(); note_new = open('note.candidate.md', encoding='utf-8').read()
i = note_new.index('\n## 41. '); j = note_new.index('\n## Files\n'); note_new_wo = note_new[:i] + note_new[j:]
out += listing('The note (`beyond-up-sets.md`), without the new section 41', note_old, note_new_wo)
out += listing("The records' front page (`even-front.md`)", open(H('~/pq2/even-front.md'), encoding='utf-8').read(), open('front.candidate.md', encoding='utf-8').read())
out += listing('The clock page (`door/README.md`)', open(H('~/door/README.md'), encoding='utf-8').read(), open('clock.candidate.md', encoding='utf-8').read())
out += listing('The page of statements (`signs-where-it-stands.md`)', open(H('~/pq2/rule/signs-where-it-stands.md'), encoding='utf-8').read(), open('signs.candidate.md', encoding='utf-8').read())
def text(p):
    t = open(H(p), encoding='utf-8').read(); t = re.sub(r'(?s)<script.*?</script>', ' ', t); t = re.sub(r'(?s)<style.*?</style>', ' ', t)
    t = re.sub(r'</(p|li|h[1-6]|tr|div|summary)>', '\n', t); return re.sub(r'[ \t]+', ' ', re.sub(r'<[^>]*>', '', t))
out += listing('The picture page (`picture.html`), its text without the tables of numbers in the script', text('~/signspicture/v10/picture.html'), text('~/signspicture/v11/picture.html'))
open('changes41.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print([l for l in out if l.endswith('changes.')], len(' '.join(out).split()), 'words')

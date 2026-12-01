"""Section 39 of the note (30 November 2026): the sharper "twice" in Lean, with a Files entry and dated lines on the
page of statements.  Built on the texts as posted.   usage: build_sec39.py [HH:MM]  (without a time the marks stay)."""
import os, re, sys
H = os.path.expanduser
def load(p): return open(H(p), encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def piece(name):
    t = load(name).rstrip('\n'); assert t, name; return t
def after(s, a, name, n=1): return rep(s, a, a + piece(name), n)
def after_line(s, start, new):
    L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith(start)]
    assert len(k) == 1, (len(k), start); L[k[0] + 1:k[0] + 1] = new; return '\n'.join(L)
def opt(name, default=''): return piece(name) if os.path.exists(name) else default
def old38(name): return piece('../round-sec38/' + name).replace('@@NOW@@', '21:32')
sec = load('section-39.draft.md').strip()
for mark in sorted(set(re.findall(r'@@([A-Z0-9]+)@@', sec))):
    if mark in ('NOW', 'READ39'): continue
    sec = rep(sec, '@@%s@@' % mark, piece(mark + '.piece.txt'))
sec = rep(sec, '@@READ39@@', opt('read39.txt', '@@READ39@@'))
open('section-39.built.md.txt', 'w', encoding='utf-8').write(sec + '\n')
s = load('~/pq2/rule/beyond-up-sets.md')
assert sec.startswith('## 39. Added @@NOW@@ UTC, 1 December:') and "## 39. " not in s and "## 38. " in s
a = "\n## Files\n"; assert s.count(a) == 1
s = s.replace(a, "\n" + sec + "\n" + a)
s = after(s, old38('files-entry38.txt'), 'files-entry39.txt')
open('note.candidate.md', 'w', encoding='utf-8').write(s)
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, "sections 9 to 38 of the working note", "sections 9 to 39 of the working note")
s = after_line(s, '*Changed 21:32 UTC, 30 November:', ['', "*Changed @@NOW@@ UTC, 1 December: a second sharper form of statement 2, for the parity twist, is accepted by Lean in private copies of mine and is not in the shared library (section 39); the changed places are two brackets dated @@NOW@@ of 1 December under statement 2 (its status and \"Where\").*"])
s = after(s, "Records: `lean-lift/union-lean/`.", 'signs-two39.txt')
L = s.split('\n'); k = [i for i, l in enumerate(L) if l == '- *Where.* Section 16.']; assert len(k) == 1, len(k)
L[k[0]] = L[k[0]] + piece('signs-where39.txt'); s = '\n'.join(L)
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))
print('the section:', len(sec.split()), 'words')

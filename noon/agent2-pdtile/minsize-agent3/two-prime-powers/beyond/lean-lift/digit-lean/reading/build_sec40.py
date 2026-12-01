"""Section 40 of the note: the inequality of section 39 for any binary digit in Lean, with a Files entry, three dated brackets
in section 39 and dated lines on the page of statements.  Built on the texts as posted (with section 39).
usage: build_sec40.py [HH:MM "D Month"]  (without a time the marks stay)."""
import os, re, sys
H = os.path.expanduser
def load(p): return open(H(p), encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def piece(name):
    t = load(name).rstrip('\n'); assert t, name; return t
def after(s, a, name, n=1): return rep(s, a, a + piece(name), n)
def opt(name, default=''): return piece(name) if os.path.exists(name) else default
sec = load('section-40.draft.md').strip()
for mark in sorted(set(re.findall(r'@@([A-Z0-9]+)@@', sec))):
    if mark in ('NOW', 'DAY', 'READ40', 'NOON40'): continue
    sec = rep(sec, '@@%s@@' % mark, piece(mark + '.piece.txt'))
sec = rep(sec, '@@READ40@@', opt('read40.txt', '@@READ40@@'))
sec = rep(sec, '@@NOON40@@', opt('noon40.txt', '@@NOON40@@'))
open('section-40.built.md.txt', 'w', encoding='utf-8').write(sec + '\n')
s = load('~/pq2/rule/beyond-up-sets.md')
assert sec.startswith('## 40. Added @@NOW@@ UTC, @@DAY@@:') and "## 40. " not in s and "## 39. " in s
a = "\n## Files\n"; assert s.count(a) == 1
s = s.replace(a, "\n" + sec + "\n" + a)
s = after(s, piece('../round-sec39/files-entry39.txt'), 'files-entry40.txt')
s = after(s, "It does not have the form for the lowest binary digit that differs among the elements when the parities are all equal", 'sec39-digit40.txt')
s = after(s, "(the lemma that divisibility by a cyclotomic polynomial depends only on the exponents modulo d is still in an auditor's file of 27 November and not in the library)", 'sec39-congr40.txt')
s = after(s, "Lean now stands behind the inequality's form for the parity digit, in exponents, and of the rest of that paragraph behind nothing but section 16's bound, which it had before.", 'sec39-last40.txt')
open('note.candidate.md', 'w', encoding='utf-8').write(s)
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, "sections 9 to 39 of the working note", "sections 9 to 40 of the working note")
L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith('*Changed ') and 'a second sharper form of statement 2, for the parity twist' in l]; assert len(k) == 1, len(k)
L[k[0] + 1:k[0] + 1] = ['', "*Changed @@NOW@@ UTC, @@DAY@@: the second sharper form of statement 2 is accepted by Lean also for the twist by any binary digit below which the exponents all agree, in private copies of mine, and is not in the shared library (section 40); the changed places are two brackets dated @@NOW@@ of @@DAY@@ under statement 2 (its status and \"Where\").*"]
s = '\n'.join(L)
s = after(s, "Records: `lean-lift/minus-lean/`; section 39.]", 'signs-two40.txt')
s = after(s, "and, for the second sharper form, sections 38 and 39]", 'signs-where40.txt')
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
now, day = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else (None, None)
for f in ('note', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now) and re.fullmatch(r'(30 November|[1-9] December)', day)
        t = t.replace('@@NOW@@', now).replace('@@DAY@@', day); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))
print('the section:', len(sec.split()), 'words')

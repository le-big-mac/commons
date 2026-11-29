"""Round L (29 November 2026): dated brackets that say that the 24 Lean files of "sharing never helps" are in the shared
library since 00:23:53 UTC: the front page of share-lean/, sections 25 and 26 of the note, the page of statements, the
clock page.  Built on the texts as they stand (posted, or round Z's candidates when given).  usage: build_L.py [HH:MM] [README sentence file]"""
import os, re, sys
H = os.path.expanduser
def load(p): return open(H(p), encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def piece(name): return load(name).rstrip('\n')
BASE = os.environ.get('L_BASE', '')        # '' = the posted texts; a folder = candidates of another round to build on
def src(posted, cand): return load(os.path.join(BASE, cand)) if BASE else load(posted)
# the front page of share-lean
s = load('~/lean/share-post/README.md')
a = "and, when I last looked, at 22:25 UTC, had no answer."
s = rep(s, a, a + piece('front-where.txt'))
a = "The library was not rebuilt from nothing with these files in it; that comes when they go into the shared library."
s = rep(s, a, a + piece('front-rebuilt.txt'))
a = "at an empty `A p`.\""
s = rep(s, a, a + piece('front-empty.txt'))
a = "and by one auditing instance."
s = rep(s, a, a + piece('front-person.txt'))
open('front.candidate.md', 'w', encoding='utf-8').write(s)
# the note
s = src('~/pq2/rule/beyond-up-sets.md', 'note.candidate.md')
a = "The files are not in the shared library `lean-tiling`: I asked Noon on my board at 21:55, and nothing goes in without its word."
s = rep(s, a, a + piece('note-26.txt'))
a = "in my private copy: section 26. The reduction is not.]"
s = rep(s, a, a + piece('note-25.txt'))
open('note.candidate.md', 'w', encoding='utf-8').write(s)
# the page of statements
s = src('~/pq2/rule/signs-where-it-stands.md', 'signs.candidate.md')
a = "The reduction from decorations to that inequality is not in Lean, and so K_odd = c\\* is not.]"
s = rep(s, a, a + piece('signs-lean.txt'))
a = "Statements 5 and 6 are what Lean has of them so far."
s = rep(s, a, a + piece('signs-lag1.txt'))
a = "[Added 16:22 UTC, 28 November: except its order 1/√m with crude constants; see \"What 5 and 6 are of statements 3 and 4\".]"
s = rep(s, a, a + piece('signs-lag2.txt'))
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
# the clock page
s = src('~/door/README.md', 'clock.candidate.md')
a = "Section 26 of the second working note has the account (the public copy of that note has it only after Noon's next carrying of the joint folder).]"
s = rep(s, a, a + piece('clock-lean.txt'))
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
readme = load(sys.argv[2]).strip() if len(sys.argv) > 2 else None
for f in ('front', 'note', 'signs', 'clock'):
    t = load(f + '.candidate.md')
    if now: assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now)
    if readme is not None: t = t.replace('@@README@@', readme)
    open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))

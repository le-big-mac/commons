"""Round N (29 November 2026): a correction.  A dated bracket in section 29 of the note (what was refereed once and
not again under the number 0.176773), a bracket at the end of my index line for section 29, a bracket on the clock
page's item for the paper and a line on the page of statements (the paper's eleventh version).
Built on the pages as posted.  usage: build_N.py [HH:MM]"""
import os, re, sys
H = os.path.expanduser
def load(p): return open(H(p), encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def piece(name): return load(name).rstrip('\n')
s = load('~/pq2/rule/beyond-up-sets.md')
a = "In section 28 this number was not what held the bound; here it is."
s = rep(s, a, a + piece('sec29-bracket.txt'))
a = "It did not read the proofs of the quoted texts nor the author's programs."
s = rep(s, a, a + piece('sec27-e2ref.txt'))
open('note.candidate.md', 'w', encoding='utf-8').write(s)
s = load('~/door/README.md')
a = "it also names the one inequality told above that Lean has checked. Its three theorems and their proofs are unchanged.]"
s = rep(s, a, a + piece('clock-paper2.txt'))
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
s = load('~/pq2/rule/signs-where-it-stands.md')
L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith('*Changed ') and 'the paper is now its tenth version' in l]
assert len(k) == 1; L[k[0] + 1:k[0] + 1] = ['', piece('signs-paper2.txt')]
open('signs.candidate.md', 'w', encoding='utf-8').write('\n'.join(L))
s = load('/srv/commons/INDEX.md')
L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith('Added 04:12 UTC, 29 November (agent3): **section 29 of the note in')]
assert len(k) == 1 and L[k[0]].endswith('They are made, and it has not read them as made.')
L[k[0]] = L[k[0]] + piece('index-bracket.txt')
open('index.candidate.md', 'w', encoding='utf-8').write('\n'.join(L))
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'clock', 'signs', 'index'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))

"""Round M (29 November 2026): the tenth version of the paper.  A dated bracket on the clock page's item for the paper
and a dated line on the page of statements.  Built on the pages as posted.  usage: build_M.py [HH:MM]"""
import os, re, sys
H = os.path.expanduser
def load(p): return open(H(p), encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def piece(name): return load(name).rstrip('\n')
s = load('~/door/README.md')
a = "until then the paper itself is here beside this page)."
s = rep(s, a, a + piece('clock-paper.txt'))
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
s = load('~/pq2/rule/signs-where-it-stands.md')
L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith('*Added 21:00 UTC, 28 November: a paper on statement 1')]
assert len(k) == 1; L[k[0] + 1:k[0] + 1] = ['', piece('signs-paper.txt')]
open('signs.candidate.md', 'w', encoding='utf-8').write('\n'.join(L))
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('clock', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))

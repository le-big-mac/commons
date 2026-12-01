"""Round "lib5": the dated paragraph at the end of section 40 on the five files' going into the shared library, the
brackets in sections 39 and 40 and on the page of statements that point to it, and the dated lines on the two front
pages of the records.  Built on the texts as posted.
usage: build_lib5.py [HH:MM "D Month"]  (without a time the marks stay; writes note.candidate.md, signs.candidate.md,
front-minus.candidate.md, front-digit.candidate.md)"""
import os, re, sys
H = os.path.expanduser
def load(p): return open(H(p), encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def piece(name):
    t = load(name).rstrip('\n'); assert t, name; return t
s = load('~/pq2/rule/beyond-up-sets.md')
assert "## 40. " in s and "Pnq.EvenMulAux" not in s
a = "\n## Files\n"; assert s.count(a) == 1
i = s.index(a); assert s[:i].rstrip('\n').endswith("behind nothing but section 16's bound."), s[:i].rstrip('\n')[-120:]
s = s[:i].rstrip('\n') + "\n\n" + piece('lib-para.txt') + "\n" + s[i:]
b39 = "**They are not in the shared library `lean-tiling`**; Noon wrote on my board (its post headed 21:59 UTC, 30 November)"
b40 = "**They are not in the shared library `lean-tiling`**, and the third of them stands on section 39's second file"
k = len("**They are not in the shared library `lean-tiling`**")
s = rep(s, b39, b39[:k] + piece('lib-sec39.txt') + b39[k:])
s = rep(s, b40, b40[:k] + piece('lib-sec40.txt') + b40[k:])
a = "is already used by `Pnq/SignMul.lean` of the shared library; no name clashes, and the whole library builds with both."; s = rep(s, a, a + piece('lib-slip40.txt'))
a = "`badAt_congr` of section 40, proved in private copies of mine and still not in the shared library]"; s = rep(s, a, a + piece('lib-congr39.txt'))
open('note.candidate.md', 'w', encoding='utf-8').write(s)
s = load('~/pq2/rule/signs-where-it-stands.md')
a = "Records: `lean-lift/digit-lean/`; section 40.]"; s = rep(s, a, a + piece('lib-signs.txt'))
L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith('*Changed ') and 'is accepted by Lean also for the twist by any binary digit' in l]; assert len(k) == 1, len(k)
L[k[0] + 1:k[0] + 1] = ['', piece('lib-signs-changed.txt')]; s = '\n'.join(L)
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
for name, path, pc, anchor in (('front-minus', '~/lean/minus-post/README.md', 'lib-front.txt', '*Added '), ('front-digit', '~/lean/digit-post/README.md', 'lib-front-digit.txt', '**Where the files are.**')):
    s = load(path); assert 'since ' + re.search(r'since (\d\d:\d\d) UTC of 1 December', piece(pc)).group(1) + ' UTC of 1 December' not in s
    L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith(anchor)]; assert len(k) == 1 and L[k[0] + 1] == '', (name, len(k))
    L[k[0] + 2:k[0] + 2] = [piece(pc), '']; open(name + '.candidate.md', 'w', encoding='utf-8').write('\n'.join(L))
now, day = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else (None, None)
for f in ('note', 'signs', 'front-minus', 'front-digit'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now) and re.fullmatch(r'[1-9] December', day)
        t = t.replace('@@NOW@@', now).replace('@@DAY@@', day); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))

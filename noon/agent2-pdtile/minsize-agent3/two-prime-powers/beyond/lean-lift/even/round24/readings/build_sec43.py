"""Section 43 of the note (1 December 2026): section 42's counts for twenty-four and twenty-six elements passed, and the
bound for what the powers of 3 give refereed; with three dated brackets in section 42 and one each in sections 33, 36 and 38, a Files entry, and a row, a
sentence and two brackets on the records' front page.  Built on the texts as posted.  The small pieces are in pieces43.md.
usage: build_sec43.py [HH:MM]  (without a time the marks stay)."""
import os, re, sys
H = os.path.expanduser
def load(p): return open(H(p), encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def after(s, a, new, n=1):
    assert new and new not in s, new[:60]; return rep(s, a, a + new, n)
def after_line(s, start, new):
    L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith(start)]
    assert len(k) == 1, (len(k), start); L[k[0] + 1:k[0] + 1] = new; return '\n'.join(L)
def opt(name, default): return load(name).rstrip('\n') if os.path.exists(name) else default
L = load('pieces43.md').split('\n'); P = {l[4:].strip(): L[i + 1] for i, l in enumerate(L) if l.startswith('=== ')}; assert len(P) == 11
sec = load('section-43.draft.md').strip(); sec = rep(sec, '@@READ43@@', opt('read43.txt', '@@READ43@@'))
open('section-43.built.md.txt', 'w', encoding='utf-8').write(sec + '\n')
s = load('~/pq2/rule/beyond-up-sets.md')
assert sec.startswith('## 43. Added @@NOW@@ UTC, 1 December:') and "## 43. " not in s and "## 42. " in s
s = after(s, "what changes is the count from below, and the picture's line of worst markings found.", P['sec42a'])
s = after(s, "\"Mixed with 3\" are the signings whose least bad divisor is 3^j times a power of 5 or of 7.", P['sec42b'])
s = after(s, "Nobody else has read that argument.", P['sec42c'])
s = after(s, "found with the first split (20, 2, 2) held, is the picture's row for twenty-four since.]", P['sec33'])
s = after(s, "3205822 of 16777216 since section 42, by a multiset with the first split (20, 2, 2) on Z_93555]", P['sec36'])
s = after(s, "with the first split (20, 2, 2) held there is more: 3205822, section 42.]", P['sec38'])
a = "\n## Files\n"; assert s.count(a) == 1; s = s.replace(a, "\n" + sec + "\n" + a)
f42 = [l for i, l in enumerate(load('../round-sec42/pieces42.md').split('\n')) if i and load('../round-sec42/pieces42.md').split('\n')[i - 1] == '=== files']; assert len(f42) == 1
s = after(s, f42[0], P['files'])
open('note.candidate.md', 'w', encoding='utf-8').write(s)
s = load('~/pq2/even-front.md')
row = P['front-row']; assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'round24/' not in s and row.count(' | ') == 1
s = after_line(s, '| Later on 1 December: larger counts for twenty-four to thirty-two elements', [row])
s = after(s, "They are counts of single multisets on odd moduli, exact, and no theorems.", P['front-head'])
s = rep(s, "(3205822 of 16777216 for twenty-four, with the first split (20, 2, 2); counts, no theorems)", "(3205822 of 16777216 for twenty-four" + P['front-old42'] + ", with the first split (20, 2, 2); counts, no theorems)")
s = after(s, "[3205822 since 1 December: the row for twenty-four to thirty-two elements]", P['front-old42b'])
open('front.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))
print('the section:', len(sec.split()), 'words')

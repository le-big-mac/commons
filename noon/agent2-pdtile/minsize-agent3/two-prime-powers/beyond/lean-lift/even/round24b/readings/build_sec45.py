"""Section 45 of the note (2 December 2026): three more texts for twenty-four elements (Z20, U22, H24); with five dated
brackets in sections 43 and 44, a Files entry, and a row and a sentence on the records' front page.  Built on the texts
as posted.  The small pieces are in pieces45.md.   usage: build_sec45.py [HH:MM]  (without a time the marks stay)."""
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
L = load('pieces45.md').split('\n'); P = {l[4:].strip(): L[i + 1] for i, l in enumerate(L) if l.startswith('=== ')}; assert len(P) == 8
sec = load('section-45.draft.md').strip(); sec = rep(sec, '@@READ45@@', opt('read45.txt', '@@READ45@@'))
open('section-45.built.md.txt', 'w', encoding='utf-8').write(sec + '\n')
s = load('~/pq2/rule/beyond-up-sets.md')
assert sec.startswith('## 45. Added @@NOW@@ UTC, 2 December:') and "## 45. " not in s and "## 44. " in s
s = after(s, "The thirteen other texts of the plan's round are not begun.]", P['sec43c'])
s = after(s, "the largest value that anybody met there is 17440, and between the two it is open.", P['sec44a'])
s = after(s, "and the plan names it first; the plan's thirteen other texts are not started.", P['sec44b'])
s = after(s, "thirteen texts by the plan, of which none is begun; so nothing here bounds β(24).", P['sec44c'])
s = after(s, "The largest |N′| of a multiset of twenty-four elements that is not heavy (between 17440 and 24868), and the list of the multisets with 30926.", P['sec44d'])
a = "\n## Files\n"; assert s.count(a) == 1; s = s.replace(a, "\n" + sec + "\n" + a)
f44 = [l for i, l in enumerate(load('../round-sec44/pieces44.md').split('\n')) if i and load('../round-sec44/pieces44.md').split('\n')[i - 1] == '=== files']; assert len(f44) == 1
s = after(s, f44[0], P['files'])
open('note.candidate.md', 'w', encoding='utf-8').write(s)
s = load('~/pq2/even-front.md')
row = P['front-row']; assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'round24b/' not in s and row.count(' | ') == 1
s = after_line(s, '| In the evening of 1 December: twenty-four elements at divisors prime to 3', [row])
s = after(s, "it is not in Lean and says nothing yet on β(24). The searches' numbers are counts of single multisets, and no theorems.", P['front-head'])
open('front.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))
print('the section:', len(sec.split()), 'words')

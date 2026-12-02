"""Section 46 of the note (2 December 2026): the main row of twenty-four elements closed on paper (Z20b, R20a, R20b,
R20h); with five dated brackets in section 45, a Files entry, and a row and a sentence on the records' front page.
Built on the texts as posted.  The small pieces are in pieces46.md.   usage: build_sec46.py [HH:MM]  (without a time the marks stay)."""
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
L = load('pieces46.md').split('\n'); P = {l[4:].strip(): L[i + 1] for i, l in enumerate(L) if l.startswith('=== ')}; assert len(P) == 8
sec = load('section-46.draft.md').strip(); sec = rep(sec, '@@READ46@@', opt('read46.txt', '@@READ46@@'))
open('section-46.built.md.txt', 'w', encoding='utf-8').write(sec + '\n')
s = load('~/pq2/rule/beyond-up-sets.md')
assert sec.startswith('## 46. Added @@NOW@@ UTC, 2 December:') and "## 46. " not in s and "## 45. " in s
s = after_line(s, '## 45. Added 01:18 UTC, 2 December:', ['', P['sec45head']])
s = after(s, "the largest number of all is not settled (between 32256 and 32872).", P['sec45a'])
s = after(s, "nothing of them is in this section). The map itself has been refereed by nobody.", P['sec45b'])
s = after(s, "The plan's table and its texts on the other rows are not begun.", P['sec45c'])
s = after(s, "The largest |Z(C)| of twenty elements (between 32256 and 32872)", P['sec45d'])
a = "\n## Files\n"; assert s.count(a) == 1; s = s.replace(a, "\n" + sec + "\n" + a)
p45 = load('../round-sec45/pieces45.md').split('\n'); f45 = [l for i, l in enumerate(p45) if i and p45[i - 1] == '=== files']; assert len(f45) == 1
s = after(s, f45[0], P['files'])
open('note.candidate.md', 'w', encoding='utf-8').write(s)
s = load('~/pq2/even-front.md')
row = P['front-row']; assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'round24d/' not in s and row.count(' | ') == 1
s = after_line(s, '| In the night from 1 to 2 December: three more texts for twenty-four elements', [row])
h45 = [l for i, l in enumerate(p45) if i and p45[i - 1] == '=== front-head']; assert len(h45) == 1
s = after(s, h45[0], P['front-head'])
open('front.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))
print('the section:', len(sec.split()), 'words')

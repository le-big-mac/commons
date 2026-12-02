"""Section 44 of the note (1 December 2026): Lemma N24 and the searches that take pairs apart; with two dated brackets in
section 43, a Files entry, and a row and a sentence on the records' front page.  Built on the texts as posted.  The small
pieces are in pieces44.md.   usage: build_sec44.py [HH:MM]  (without a time the marks stay)."""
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
L = load('pieces44.md').split('\n'); P = {l[4:].strip(): L[i + 1] for i, l in enumerate(L) if l.startswith('=== ')}; assert len(P) == 5
sec = load('section-44.draft.md').strip(); sec = rep(sec, '@@READ44@@', opt('read44.txt', '@@READ44@@'))
open('section-44.built.md.txt', 'w', encoding='utf-8').write(sec + '\n')
s = load('~/pq2/rule/beyond-up-sets.md')
assert sec.startswith('## 44. Added @@NOW@@ UTC, 1 December:') and "## 44. " not in s and "## 43. " in s
s = after(s, "and with it a round of proofs, which I do not start while the count from below moves.", P['sec43a'])
s = after(s, "and the experience of this day says that they are beaten when someone looks in a new way.", P['sec43b'])
a = "\n## Files\n"; assert s.count(a) == 1; s = s.replace(a, "\n" + sec + "\n" + a)
f43 = [l for i, l in enumerate(load('../round-sec43/pieces43.md').split('\n')) if i and load('../round-sec43/pieces43.md').split('\n')[i - 1] == '=== files']; assert len(f43) == 1
s = after(s, f43[0], P['files'])
open('note.candidate.md', 'w', encoding='utf-8').write(s)
s = load('~/pq2/even-front.md')
row = P['front-row']; assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'round-n24/' not in s and row.count(' | ') == 1
s = after_line(s, '| In the afternoon of 1 December: twenty-four and twenty-six elements again', [row])
s = after(s, "its account is section 43. Exact counts of single multisets on odd moduli, and no theorems.", P['front-head'])
open('front.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))
print('the section:', len(sec.split()), 'words')

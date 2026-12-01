"""Section 42 of the note (1 December 2026): larger counts for twenty-four to thirty-two elements, with dated brackets at
the three places where the note gives 3204966 as the most for twenty-four, a Files entry, and a row, a sentence and a
bracket on the records' front page.  Built on the texts as posted.  The small pieces are in pieces42.md.
usage: build_sec42.py [HH:MM]  (without a time the marks stay)."""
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
L = load('pieces42.md').split('\n'); P = {l[4:].strip(): L[i + 1] for i, l in enumerate(L) if l.startswith('=== ')}; assert len(P) == 7
sec = load('section-42.draft.md').strip(); sec = rep(sec, '@@READ42@@', opt('read42.txt', '@@READ42@@'))
open('section-42.built.md.txt', 'w', encoding='utf-8').write(sec + '\n')
s = load('~/pq2/rule/beyond-up-sets.md')
assert sec.startswith('## 42. Added @@NOW@@ UTC, 1 December:') and "## 42. " not in s and "## 41. " in s
s = after(s, "and that later marking is the picture's row for twenty-four now]", P['sec33'])
s = after(s, "**Twenty-four elements: 3204966 of 16777216**", P['sec36'])
s = after(s, "and for twenty-four elements nothing above the 3204966 of section 36, in few starts (5 and 4 on the two moduli tried).", P['sec38'])
a = "\n## Files\n"; assert s.count(a) == 1; s = s.replace(a, "\n" + sec + "\n" + a)
f41 = [l for i, l in enumerate(load('../round-sec41/pieces41.md').split('\n')) if i and load('../round-sec41/pieces41.md').split('\n')[i - 1] == '=== files']; assert len(f41) == 1
s = after(s, f41[0], P['files'])
open('note.candidate.md', 'w', encoding='utf-8').write(s)
s = load('~/pq2/even-front.md')
row = P['front-row']; assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'twenty-four/' not in s and row.count(' | ') == 1
s = after_line(s, '| In the early morning of 1 December: twenty-two elements exactly', [row])
s = after(s, "its account is section 41. It is on paper: ten texts with twenty-two referees, each referee in two looks; and not in Lean.", P['front-head'])
s = rep(s, "and 3204966 of 16777216);", "and 3204966 of 16777216" + P['front-old24'] + ");")
open('front.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))
print('the section:', len(sec.split()), 'words')

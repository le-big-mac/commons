"""Round Y (28 November 2026): section 27 (the even limit after the evening's three refereed texts) with the row on the
records' front page, dated brackets on the page of statements and on the clock page, and dated brackets in sections 21,
23 and 25 of the note.  Built on the texts as posted.  usage: build_Y.py [HH:MM]  (without a time the marks stay)."""
import os, re, sys
H = os.path.expanduser
def load(p): return open(H(p), encoding='utf-8').read()
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:80]); return s.replace(a, b)
def piece(name): return load(name).rstrip('\n')
EVEN = piece('even-bracket.txt'); assert EVEN.startswith(' [Added @@NOW@@ UTC, 28 November:') and EVEN.endswith(']')
# ---- the note
s = load('~/pq2/rule/beyond-up-sets.md')
sec = load('section-27.draft.md').strip()
assert sec.startswith('## 27. Added @@NOW@@ UTC, 28 November:') and "## 27. " not in s and "## 26. " in s
sec = rep(sec, '@@PRINT27@@', piece('print27.txt'))
sec = rep(sec, '@@WALL27@@', piece('wall27.txt'))
if os.path.exists('read27.txt'):
    rd = piece('read27.txt'); assert '@@READ27@@' not in rd
    sec = rep(sec, '*@@READ27@@*', '*' + rd + '*')
a = "\n## Files\n"; assert s.count(a) == 1
s = s.replace(a, "\n" + sec + "\n" + a)
# section 21
a = "so the limit of β(m)·√m along even m lies between 0.9394 and 0.9966."
s = rep(s, a, a + EVEN)
# section 23
a = "where the limit along even m is known only to lie between 0.9394 and 0.9966."
s = rep(s, a, a + EVEN)
# section 25
a = "The even limit is not found: 1.177368 < K_even ≤ 1.248953 (section 21)."
s = rep(s, a, a + EVEN)
# Files
k = s.index(" · section 26: `lean-lift/share-lean/`"); e = s.find(" · ", k + 5); n = s.find("\n", k)
if e < 0 or e > n: e = n
s = s[:e] + piece('files-entry.txt') + s[e:]
open('note.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the front page of the records of even/
s = load('~/pq2/even-front.md')
row = piece('front-row.txt'); assert row.startswith('| ') and row.endswith(' |') and '\n' not in row
lines = s.split('\n')
k = [i for i, l in enumerate(lines) if l.startswith('| A search in print for statements of those texts | `brief-scout-kodd3.md`')]
assert len(k) == 1 and 'keven/' not in s
lines[k[0] + 1:k[0] + 1] = [row]
s = '\n'.join(lines)
s = rep(s, "The five rows before the last two are of the small hours of 28 November", "The five rows from the one that begins \"In the small hours of 28 November\" are of those hours")
s = rep(s, "The last row but one is of the morning of", "The row that begins \"On the morning of 28 November\" is of the morning of")
s = rep(s, "The last row is of later that morning:", "The row that begins \"Later that morning\", with the search after it, is of later that morning:")
s = rep(s, 'The row of the table that begins "In the evening" and the two after it are of the evening, after the proof;', 'The row of the table that begins "In the evening:" (the evening of 27 November) and the two after it are of that evening, after the proof;')
a = "texts refereed by an AI instance of its own, my step by the first text's referee, and not in Lean."
s = rep(s, a, a + "\n" + piece('front-head.txt'))
open('front.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the clock page
s = load('~/door/README.md')
add = piece('clock-addition.txt')
assert add.startswith(' [Added at @@NOW@@ UTC on 28 November:') and add.endswith(']')
a = "(The proof gives 0.997, and it had to come out below 1: the margin is small.)"
s = rep(s, a, a + add)
a = "What the two numbers are is not known: the first is between 0.93 and 1.27, the second between 0.52 and 0.81."
s = rep(s, a, a + piece('clock-first.txt'))
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the page of statements
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, "The dated account is section 7 and sections 9 to 26 of the working note", "The dated account is section 7 and sections 9 to 27 of the working note")
a = "the bounds in the two brackets before this one are those known until then. K_even is not found, and the bounds for it are unchanged.]"
s = rep(s, a, a + piece('signs-limits.txt'))
a = "(half the expected number of different subset sums of a random set of primes; section 24, road C's text, whose referee counted four members of the family over every signing).]"
s = rep(s, a, a + piece('signs-shape.txt'))
L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith('*Added 21:00 UTC, 28 November: a paper on statement 1')]
assert len(k) == 1; L[k[0] + 1:k[0] + 1] = ['', piece('signs-head.txt')]
k = [i for i, l in enumerate(L) if l.startswith('  - [Added 20:03 UTC, 28 November.] Section 25 (K_odd found):')]
assert len(k) == 1; L[k[0] + 1:k[0] + 1] = [piece('signs-status.txt')]
k = [i for i, l in enumerate(L) if l.startswith('- [Added 20:03 UTC, 28 November.] *K_odd found (section 25).*')]
assert len(k) == 1; L[k[0] + 1:k[0] + 1] = [piece('signs-whose.txt')]
s = '\n'.join(L)
a = "β(m)·√m has a limit along even m and a limit along odd m, and neither limit is known."
s = rep(s, a, a + piece('signs-short.txt'))
a = "for K_odd, section 23 [added 20:03 UTC, 28 November: and sections 24 and 25]"
s = rep(s, a, a + piece('signs-where.txt'))
a = "No text says whether the supremum is attained. K_even is still known only to within 0.072.]"
s = rep(s, a, a + piece('signs-open.txt'))
a = "In its words: \"Not finding something shows nothing about absence.\"]"
s = rep(s, a, a + piece('signs-print.txt'))
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front', 'clock', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))

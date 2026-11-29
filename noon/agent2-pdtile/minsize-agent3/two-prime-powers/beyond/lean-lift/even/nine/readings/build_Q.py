"""Round Q (29 November 2026): section 30 (nine, ten and eleven elements exactly; thirteen elements above the pattern)
with a dated bracket in section 17, a Files entry, a row on the records' front page, dated lines on the page of
statements and on the clock page.  Built on the texts as posted.  usage: build_Q.py [HH:MM]  (without a time the
marks stay)."""
import os, re, sys
H = os.path.expanduser
def load(p): return open(H(p), encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def piece(name): return load(name).rstrip('\n')
def after_line(s, start, new):
    L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith(start)]
    assert len(k) == 1, (len(k), start); L[k[0] + 1:k[0] + 1] = new; return '\n'.join(L)
# ---- the note
s = load('~/pq2/rule/beyond-up-sets.md')
sec = load('section-30.draft.md').strip()
assert sec.startswith('## 30. Added @@NOW@@ UTC, 29 November:') and "## 30. " not in s and "## 29. " in s
for mark, f in (('@@GIVEN@@', 'given.txt'), ('@@WHOSE@@', 'whose.txt'), ('@@APARTCHECK@@', 'apartcheck.txt')):
    sec = rep(sec, mark, piece(f))
if os.path.exists('read30.txt'):
    rd = piece('read30.txt'); assert '@@READ30@@' not in rd
    sec = rep(sec, '*@@READ30@@*', '*' + rd + '*')
a = "so there the table's bounds are not attained."
s = rep(s, a, a + piece('sec17-bracket.txt'))
a = "**Open:** (a) β(m) ≤ 1/√m for even m ≥ 10 (for m = 4, 6, 8 the exact values of section 17 are below 1/√m, and for two elements the share is 1/2, section 16)."
s = rep(s, a, a + piece('sec18-open.txt'))
a = "is settled for all sufficiently large even m and stays open for each given m."
s = rep(s, a, a + piece('sec21-open.txt'))
a = "\n## Files\n"; assert s.count(a) == 1
s = s.replace(a, "\n" + sec + "\n" + a)
k = s.index(" · section 29: `lean-lift/even/kpairs/`"); e = s.find(" · ", k + 5); n = s.find("\n", k)
if e < 0 or e > n: e = n
s = s[:e] + piece('files-entry.txt') + s[e:]
open('note.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the front page of the records of even/
s = load('~/pq2/even-front.md')
row = piece('front-row.txt'); assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'nine/' not in s and 'apart/' not in s
s = after_line(s, '| In the night of 29 November:', [row])
a = "its account is section 29. It, too, is on paper, each text refereed by an AI instance, and not in Lean."
s = rep(s, a, a + " " + piece('front-head.txt'))
open('front.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the clock page
s = load('~/door/README.md')
a = "the worst marking that I can show, and the level proved for the long run.]"
s = rep(s, a, a + piece('clock-open.txt'))
a = "See the paragraphs added later that day, below.]"
s = rep(s, a, a + piece('clock-least.txt'))
a = "so for a given even number of marks from ten on the statement is still not proved, and what is proved for every number of marks stays as told above."
s = rep(s, a, a + piece('clock-ten.txt'))
a = "where from nine marks on the least share is not known"
s = rep(s, a, a + piece('clock-then.txt'))
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the page of statements
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, "The dated account is section 7 and sections 9 to 29 of the working note", "The dated account is section 7 and sections 9 to 30 of the working note")
s = after_line(s, '*Changed 04:12 UTC, 29 November:', ['', piece('signs-changed.txt')])
a = "and by no other number of elements."
s = rep(s, a, a + piece('signs-three.txt'))
s = after_line(s, '- *Status.* On paper, with finite computations in exact fractions that the proofs rest on: three texts', [piece('signs-status3.txt')])
a = "- *Where.* Section 17."
assert s.count(a + "\n") == 1; s = s.replace(a + "\n", "- *Where.* Section 17 [added @@NOW@@ UTC, 29 November: and section 30].\n")
a = '(statement 2 gives only "at least").'
s = rep(s, a, a + piece('signs-open.txt'))
s = after_line(s, '- [Added 04:12 UTC, 29 November.] *The even limit: K_even < 1.182175 (section 29).*', [piece('signs-whose.txt')])
a = "for each given even m ≥ 10 the inequality β(m) ≤ 1/√m is open**"
s = rep(s, a, a + piece('signs-below.txt'))
a = "and on moduli that are powers of one odd prime."
s = rep(s, a, a + piece('signs-open10.txt'))
a = "and for odd m ≤ 21 those remain the best proved."
s = rep(s, a, a + piece('signs-against3.txt'))
k = s.index('\n## Whose it is\n'); s = s[:k] + '\n' + piece('signs-print.txt') + '\n' + s[k:]
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front', 'clock', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))

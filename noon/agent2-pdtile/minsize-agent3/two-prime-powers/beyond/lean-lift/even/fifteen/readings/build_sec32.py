"""Section 32 of the note (29 November 2026): fourteen and fifteen elements exactly, if the two texts stand, with dated
brackets in sections 17, 18, 21, 30 and 31, a Files entry, a row and a sentence on the records' front page, dated
lines on the page of statements, and the clock page's short account of the question about signs brought up to date
(the account of round 32, not the kept paragraph).  Built on the texts as posted.  usage: build_sec32.py [HH:MM]"""
import os, re, sys
H = os.path.expanduser
def load(p): return open(H(p), encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def piece(name):
    t = load(name).rstrip('\n'); assert t, name; return t
def after(s, a, name): return rep(s, a, a + piece(name))
def after_line(s, start, new):
    L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith(start)]
    assert len(k) == 1, (len(k), start); L[k[0] + 1:k[0] + 1] = new; return '\n'.join(L)
# ---- the note
s = load('~/pq2/rule/beyond-up-sets.md')
sec = load('section-32.draft.md').strip()
assert sec.startswith('## 32. Added @@NOW@@ UTC, 29 November:') and "## 32. " not in s and "## 31. " in s
for mark, f in (('@@GIVEN@@', 'given.txt'), ('@@WHOSE@@', 'whose.txt')):
    sec = rep(sec, mark, piece(f))
if os.path.exists('read32.txt'):
    rd = piece('read32.txt'); assert '@@' not in rd
    sec = rep(sec, '*@@READ32@@*', '*' + rd + '*')
s = after(s, "attained on Z_90 and Z_30030.]", 'sec17-bracket.txt')
s = after(s, "β(12) = 539/2048 < 1/√12 (section 31).]", 'sec18-open.txt')
s = after(s, "(section 31: β(12) = 539/2048 < 1/√12); for each given even m ≥ 14 it stays open.]", 'sec21-open.txt')
s = after(s, "For m = 15 and 17 nothing says so.]", 'sec30-fifteen.txt')
s = after(s, "So β(14) ≥ 2019/8192; the lowest ceiling proved that the picture's program found in the records is 2759/8192. No referee recounted it.", 'sec31-fourteen.txt')
s = after(s, "Neither is a search that settles anything.", 'sec31-search.txt')
s = after(s, "holds for twelve too, given the texts; for each given even m ≥ 14 it is as open as it was.", 'sec31-open14.txt')
s = after(s, "for the row (10, 1, 1) the unread Remark A′ says that 100 is not (98, attained).", 'sec31-row66.txt')
s = after(s, "(section 31). For each given even m ≥ 14 it is as open as it was.]", 'sec30-even14.txt')
s = after(s, "[Added 12:30 UTC, 29 November: up to thirteen marks since section 31.]", 'sec30-dots15.txt')
s = after(s, "The picture page has its dots on the line up to thirteen marks and new markings for fourteen and sixteen.", 'sec31-dots15.txt')
s = after(s, "So β(16) ≥ 7587/32768; the lowest ceiling proved that the picture's program found in the records is 10737/32768.", 'sec31-sixteen.txt')
s = after(s, "For the other first splits 1194 holds in place of 1226 (its Remark F′; the largest count that anyone met there is 1086).", 'sec31-1146.txt')
s = after(s, "**What is not done.** Fourteen elements: between 2019/8192 and 2759/8192; sixteen: between 7587/32768 and 10737/32768; T12's part 7 says what its method would need. Fifteen: T13's part 7 has arithmetic for it (\"unproved\"); the multiset of section 30's kind has 4654 of 32768.", 'sec31-notdone.txt')
a = "\n## Files\n"; assert s.count(a) == 1
s = s.replace(a, "\n" + sec + "\n" + a)
k = s.index(" · section 31: `lean-lift/even/twelve/`"); e = s.find(" · ", k + 5); n = s.find("\n", k)
if e < 0 or e > n: e = n
s = s[:e] + piece('files-entry.txt') + s[e:]
open('note.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the front page of the records of even/
s = load('~/pq2/even-front.md')
row = piece('front-row.txt'); assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'fifteen/' not in s and row.count(' | ') == 1
s = after_line(s, '| Later in the morning of 29 November:', [row])
a = "its account is section 31. It, too, is on paper, each text refereed by two AI instances, and not in Lean."
s = rep(s, a, a + " " + piece('front-head.txt'))
open('front.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the clock page: the short account of the question about signs (the h3 part of round 32), brought up to date
s = load('~/door/README.md')
s = rep(s, "**For three to thirteen marks the worst case is known exactly**, on paper.", "**For three to fifteen marks the worst case is known exactly**, on paper.")
s = after(s, "| 13 | 315 in 2,048 (15%) | 315 in 1,024 (31%) |", 'clock-rows.txt')
s = rep(s, "**Not known**, among other things: the worst case exactly from fourteen marks on,", "**Not known**, among other things: the worst case exactly from sixteen marks on,")
s = after(s, '(named under "For those who want to check").', 'clock-more.txt')
s = after(s, "From fourteen marks on it is still not proved for any given even number.]", 'clock-proved14.txt')
s = after(s, "From fourteen marks on it is not known exactly.]", 'clock-least14.txt')
s = after(s, "[and since later that day for twelve and thirteen]", 'clock-since.txt')
s = s.rstrip('\n') + '\n\n' + piece('clock-last.txt') + '\n'
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the page of statements
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, "sections 9 to 31 of the working note", "sections 9 to 32 of the working note")
s = after_line(s, '*Changed 12:30 UTC, 29 November:', ['', piece('signs-changed.txt')])
s = after(s, "(conditions (i) to (vi) of section 31; what lies deeper or at further primes is free).]", 'signs-three.txt')
s = after_line(s, '  - [Added 12:30 UTC, 29 November.] Section 31 (twelve and thirteen elements):', [piece('signs-status3.txt')])
s = after(s, "[added 12:30 UTC, 29 November: and section 31]", 'signs-where.txt')
s = after(s, "β(12) = 539/2048 < 1/√12 (section 31). It is open for each given even m ≥ 14.]", 'signs-below.txt')
s = after(s, "[Added 12:30 UTC, 29 November: and for m = 12 and 13 the exact values of section 31, given that text and the first text of section 30.]", 'signs-against3.txt')
s = after(s, "(section 31: 539/2048 < 1/√12); open for each given even m ≥ 14.]", 'signs-open10.txt')
s = after(s, "and the lowest ceiling proved that the picture's program found in the records is 2759/8192.]", 'signs-open.txt')
s = after_line(s, '- [Added 12:30 UTC, 29 November.] *Twelve and thirteen elements (section 31).*', [piece('signs-whose.txt')])
k = s.index('\n## Whose it is\n'); s = s[:k] + '\n' + piece('signs-print.txt') + '\n' + s[k:]
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front', 'clock', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))

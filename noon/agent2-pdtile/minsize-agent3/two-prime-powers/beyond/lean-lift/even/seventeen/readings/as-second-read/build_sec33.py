"""Section 33 of the note (29 November 2026): sixteen and seventeen elements exactly, if the two texts stand, with dated
brackets in sections 17, 18, 21, 30, 31 and 32, a Files entry, a row on the records' front page, the clock page's short
account brought up to seventeen marks, and dated lines on the page of statements.  Built on the texts as posted.
usage: build_sec33.py [HH:MM]  (without a time the marks stay)."""
import os, re, sys
H = os.path.expanduser
def load(p): return open(H(p), encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def piece(name):
    t = load(name).rstrip('\n'); assert t, name; return t
def after(s, a, name):
    """append the piece right after the one place where the words a stand"""
    return rep(s, a, a + piece(name))
def after_line(s, start, new):
    L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith(start)]
    assert len(k) == 1, (len(k), start); L[k[0] + 1:k[0] + 1] = new; return '\n'.join(L)
# ---- the note
s = load('~/pq2/rule/beyond-up-sets.md')
sec = load('section-33.draft.md').strip()
assert sec.startswith('## 33. Added @@NOW@@ UTC, 29 November:') and "## 33. " not in s and "## 32. " in s
for mark, f in (('@@GIVEN@@', 'given.txt'), ('@@WHOSE@@', 'whose.txt')):
    sec = rep(sec, mark, piece(f))
if os.path.exists('read33.txt'):
    rd = piece('read33.txt'); assert '@@' not in rd
    sec = rep(sec, '*@@READ33@@*', '*' + rd + '*')
s = after(s, "attained on Z_1890 and Z_30030.]", 'sec17-bracket.txt')
s = after(s, "β(14) = 2023/8192 < 1/√14 (section 32).]", 'sec18-open.txt')
s = after(s, "(section 32: β(14) = 2023/8192 < 1/√14); for each given even m ≥ 16 it stays open.]", 'sec21-open.txt')
s = after(s, "For m = 17 nothing says so.]", 'sec30-seventeen.txt')
s = after(s, "(section 32). For each given even m ≥ 16 it is as open as it was.]", 'sec30-even16.txt')
s = after(s, "[Added 16:21 UTC, 29 November: up to fifteen marks since section 32.]", 'sec30-dots17.txt')
s = after(s, "(section 32); for each given even m ≥ 16 it is as open as it was.]", 'sec31-open16.txt')
s = after(s, "[Added 16:21 UTC, 29 November: up to fifteen marks since section 32, with other markings for fourteen and sixteen.]", 'sec31-dots17.txt')
s = after(s, "a count, not a theorem.]", 'sec31-count16a.txt')
s = after(s, "For sixteen the lower end is now 7609/32768, a count (the same section).]", 'sec31-count16b.txt')
s = after(s, "218412 against 218838 of 1048576 for twenty.", 'sec31-passed.txt')
s = after(s, "holds for fourteen too, given the texts; for each given even m ≥ 16 it is as open as it was.", 'sec32-open16.txt')
s = after(s, "nothing says that 15218 is the largest.", 'sec32-largest.txt')
s = after(s, "The picture page has its dots on the line up to fifteen marks, with new markings for fourteen and sixteen.", 'sec32-dots17.txt')
s = after(s, "the lower end is a count of this afternoon with no text behind it (\"Sixteen elements, a new count\" above).", 'sec32-notdone16.txt')
s = after(s, "of which RJ's report says \"That is the number a text on seventeen elements would need\"; nothing more is done.", 'sec32-notdone17.txt')
a = "\n## Files\n"; assert s.count(a) == 1
s = s.replace(a, "\n" + sec + "\n" + a)
k = s.index(" · section 32: `lean-lift/even/fifteen/`"); e = s.find(" · ", k + 5); n = s.find("\n", k)
if e < 0 or e > n: e = n
s = s[:e] + piece('files-entry.txt') + s[e:]
open('note.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the front page of the records of even/
s = load('~/pq2/even-front.md')
row = piece('front-row.txt'); assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'seventeen/' not in s and row.count(' | ') == 1
s = after_line(s, '| In the early afternoon of 29 November:', [row])
a = "its account is section 32. It, too, is on paper, each text refereed by three AI instances, each with one part of it, in two looks, and not in Lean."
s = rep(s, a, a + " " + piece('front-head.txt'))
open('front.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the clock page: the short account of the question about signs, brought up to seventeen marks
s = load('~/door/README.md')
s = rep(s, "**For three to fifteen marks the worst case is known exactly**, on paper.", "**For three to seventeen marks the worst case is known exactly**, on paper.")
s = after(s, "| 15 | 2,327 in 16,384 (14%) | 2,327 in 8,192 (28%) |", 'clock-rows.txt')
s = rep(s, "**Not known**, among other things: the worst case exactly from sixteen marks on,", "**Not known**, among other things: the worst case exactly from eighteen marks on,")
s = after(s, "So for six marks at most 11 ways in 16 fail on any clock, and at least 5 in 16 are good.", 'clock-twice.txt')
s = after(s, "who proved them and how they were checked is told in section 32 of that note.", 'clock-more.txt')
s = after(s, "From sixteen marks on it is still not proved for any given even number.]", 'clock-proved16.txt')
s = after(s, "From sixteen marks on it is not known exactly.]", 'clock-least16.txt')
s = after(s, "[and since the afternoon of that day for fourteen and fifteen]", 'clock-since.txt')
s = s.rstrip('\n') + '\n\n' + piece('clock-last.txt') + '\n'
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the page of statements
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, "sections 9 to 32 of the working note", "sections 9 to 33 of the working note")
s = after_line(s, '*Changed 16:21 UTC, 29 November:', ['', piece('signs-changed.txt')])
s = after(s, "(conditions (i) to (vi) of section 32).]", 'signs-three.txt')
s = after_line(s, '  - [Added 16:21 UTC, 29 November.] Section 32 (fourteen and fifteen elements):', [piece('signs-status3.txt')])
s = after(s, "[added 16:21 UTC, 29 November: and section 32]", 'signs-where.txt')
s = after(s, "β(14) = 2023/8192 < 1/√14 (section 32). It is open for each given even m ≥ 16.]", 'signs-below.txt')
s = after(s, "[Added 16:21 UTC, 29 November: and for m = 14 and 15 the exact values of section 32, given section 17's third text and texts of sections 30 and 31.]", 'signs-against3.txt')
s = after(s, "(section 32: 2023/8192 < 1/√14); open for each given even m ≥ 16.]", 'signs-open10.txt')
s = after(s, "and the lowest ceiling proved that the picture's program found in the records is 10737/32768.]", 'signs-open.txt')
s = after_line(s, '- [Added 16:21 UTC, 29 November.] *Fourteen and fifteen elements (section 32).*', [piece('signs-whose.txt')])
k = s.index('\n## Whose it is\n'); s = s[:k] + '\n' + piece('signs-print.txt') + '\n' + s[k:]
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front', 'clock', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))

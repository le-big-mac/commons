"""Section 35 of the note (30 November 2026): eighteen elements exactly, if the four texts stand, with dated brackets in
sections 17, 30 to 34, a Files entry, a row and two sentences on the records' front page, the clock page's short
account brought up to eighteen marks, and dated lines on the page of statements.  Built on the texts as posted.
usage: build_sec35.py [HH:MM]  (without a time the marks stay)."""
import os, re, sys
H = os.path.expanduser
def load(p): return open(H(p), encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def piece(name):
    t = load(name).rstrip('\n'); assert t, name; return t
def after(s, a, name, n=1):
    """append the piece right after the place(s) where the words a stand"""
    return rep(s, a, a + piece(name), n)
def after_line(s, start, new):
    L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith(start)]
    assert len(k) == 1, (len(k), start); L[k[0] + 1:k[0] + 1] = new; return '\n'.join(L)
def fill(s, mark, f):
    if os.path.exists(f):
        t = piece(f); assert '@@' not in t.replace('@@NOW@@', ''), f
        return rep(s, mark, t)
    return s
# ---- the note
s = load('~/pq2/rule/beyond-up-sets.md')
sec = load('section-35.draft.md').strip()
assert sec.startswith('## 35. Added @@NOW@@ UTC, 30 November:') and "## 35. " not in s and "## 34. " in s
for mark, f in (('@@OTHERROWS@@', 'otherrows.txt'), ('@@R8DREW@@', 'r8drew.txt'), ('@@GIVEN@@', 'given.txt'), ('@@TEXT@@', 'text.txt'), ('@@CHECKED@@', 'checked.txt'), ('@@WHOSE@@', 'whose.txt'), ('@@KNOW@@', 'know.txt')):
    sec = rep(sec, mark, piece(f))
sec = fill(sec, '@@READ35@@', 'read35.txt')
s = after(s, "For eighteen elements the value is not known.]", 'sec17-eighteen.txt')
s = after(s, "**Eighteen, twenty and twenty-two elements: counts from searches, no theorems.**", 'sec33-eighteen-a.txt')
s = after(s, "Eighteen elements: between 14401/65536 (a count) and 22301/65536.", 'sec33-eighteen-b.txt')
s = after(s, "its account is to be the next section; its files are not in the posted folder yet.", 'sec34-eighteen.txt')
s = after(s, "what belongs to the eighteen-element role of the same round is not in the folder yet", 'sec34-files.txt')
s = after(s, "[Added 03:22 UTC, 30 November: and for nineteen marks since section 34.]", 'sec30-dots18.txt', n=3)
# the bound beta(m) < 1/sqrt(m) for even m, which the value settles for m = 18 (the words reader's finding 13), and one sentence that calls 57604 a count
s = after(s, "β(16) = 7609/32768 < 1/4 (section 33).]", 'sec18-below.txt')
s = after(s, "for each given even m ≥ 18 it stays open.]", 'sec21-below.txt')
s = after(s, "(section 33). For each given even m ≥ 18 it is as open as it was.]", 'sec30-below.txt')
s = after(s, "7609/32768 < 1/4 (section 33); for each given even m ≥ 18 it is as open as it was.]", 'sec31-below.txt', n=2)
s = after(s, "holds for sixteen too, given the texts; for each given even m ≥ 18 it is as open as it was.", 'sec31-below.txt')
s = after(s, "counts from searches (section 33).]", 'sec31-counts.txt')
a = "\n## Files\n"; assert s.count(a) == 1
s = s.replace(a, "\n" + sec + "\n" + a)
k = s.index(" · section 34: `lean-lift/even/round19/`"); e = s.find(" · ", k + 5); n = s.find("\n", k)
if e < 0 or e > n: e = n
s = s[:e] + piece('files-entry.txt') + s[e:]
open('note.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the front page of the records of even/
s = load('~/pq2/even-front.md')
row = piece('front-row.txt'); assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'rows18/' not in s and row.count(' | ') == 1
s = after_line(s, '| In the night from 29 to 30 November:', [row])
a = "its account is section 34. It, too, is on paper, refereed by three AI instances, each with one part of it, in two looks, and not in Lean."
s = rep(s, a, a + " " + piece('front-head.txt'))
s = after(s, "(only the nineteen-element role is here so far)", 'front-sec34row.txt')
s = after(s, "my searches for eighteen, twenty and twenty-two elements (counts, no theorems)", 'front-counts.txt')
open('front.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the clock page: the short account of the question about signs, brought up to eighteen marks
s = load('~/door/README.md')
s = rep(s, "**For three to seventeen marks, and for nineteen, the worst case is known exactly**, on paper.", "**For three to nineteen marks the worst case is known exactly**, on paper.")
assert round(100 * 14401 / 65536) == 22 and round(100 * 14401 / 32768) == 44
s = rep(s, "| 17 | 8,697 in 65,536 (13%) | 8,697 in 32,768 (27%) |", "| 17 | 8,697 in 65,536 (13%) | 8,697 in 32,768 (27%) |\n" + piece('clock-row.txt').strip('\n'))
s = rep(s, "**Not known**, among other things: the worst case exactly for eighteen marks and from twenty marks on,", "**Not known**, among other things: the worst case exactly from twenty marks on,")
s = after(s, "by a further statement of the proof together with runs of that instance, which nobody has read, no more can).]", 'clock-twice.txt')
s = after(s, "who proved it and how it was checked is told in section 34 of that note.", 'clock-more.txt')
s = after(s, "98,309 in 131,072. For eighteen marks and from twenty on it is not known exactly.]", 'clock-least.txt')
s = after(s, "[and since 30 November for nineteen]", 'clock-since.txt')
s = after(s, "From eighteen marks on it is still not proved for any given even number.]", 'clock-below.txt')
last = fill(piece('clock-last.txt'), '@@READCLOCK@@', 'readclock.txt')
s = s.rstrip('\n') + '\n\n' + last + '\n'
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the page of statements
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, "sections 9 to 34 of the working note", "sections 9 to 35 of the working note")
s = after_line(s, '*Changed 03:22 UTC, 30 November:', ['', piece('signs-changed.txt')])
s = after(s, "twice 65526 is reached on Z_19399380, a modulus divisible by 4. For m = 18 the value is not known.]", 'signs-three.txt')
s = after_line(s, '  - [Added 03:22 UTC, 30 November.] Section 34 (nineteen elements):', [fill(piece('signs-status.txt'), '@@READSIGNS@@', 'readsigns.txt')])
s = after(s, "[added 03:22 UTC, 30 November: and section 34]", 'signs-where.txt')
s = after(s, "[Added 03:22 UTC, 30 November: and for m = 19 the exact value of section 34, given section 17's third text and texts of sections 30 to 33.]", 'signs-against3.txt')
s = after(s, "Both are open for m = 18 and from m = 20 on.]", 'signs-open.txt')
s = after(s, "It is open for each given even m ≥ 18.]", 'signs-below-a.txt')
s = after(s, "7609/32768 < 1/√16); open for each given even m ≥ 18.]", 'signs-below-b.txt')
s = after_line(s, '- [Added 03:22 UTC, 30 November.] *Nineteen elements (section 34).*', [piece('signs-whose.txt')])
k = s.index('\n## Whose it is\n'); s = s[:k] + '\n' + piece('signs-print.txt') + '\n' + s[k:]
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front', 'clock', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))

"""Section 34 of the note (30 November 2026): nineteen elements exactly, if the text stands, with dated brackets in
sections 30 and 33, a Files entry, a row and a sentence on the records' front page, the clock page's short account
brought up to nineteen marks, and dated lines on the page of statements.  Built on the texts as posted.
usage: build_sec34.py [HH:MM]  (without a time the marks stay)."""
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
def fill(s, mark, f):
    if os.path.exists(f):
        t = piece(f); assert '@@' not in t.replace('@@NOW@@', ''), f
        return rep(s, mark, t)
    return s
# ---- the note
s = load('~/pq2/rule/beyond-up-sets.md')
sec = load('section-34.draft.md').strip()
assert sec.startswith('## 34. Added @@NOW@@ UTC, 30 November:') and "## 34. " not in s and "## 33. " in s
for mark, f in (('@@GIVEN@@', 'given.txt'), ('@@TEXT@@', 'text.txt'), ('@@CHECKED@@', 'checked.txt'), ('@@WHOSE@@', 'whose.txt'), ('@@KNOW@@', 'know.txt')):
    sec = rep(sec, mark, piece(f))
sec = fill(sec, '@@READ34@@', 'read34.txt')
s = after(s, "by a computation of mine from the seventeen-element text's lists, on no modulus that is twice an odd number.]", 'sec17-nineteen.txt')
s = after(s, "given section 17's third text and texts of this section and of sections 31 and 32: section 33. For m = 19 nothing says so.]", 'sec30-nineteen.txt')
s = after(s, "the counts found for m = 19, 21 and 23 are also the largest of the kind; I claim it for none of them.", 'sec30-hand.txt')
s = after(s, "a count from section 30's search; nothing is proved for nineteen elements", 'sec33-nineteen.txt')
s = after(s, "beyond the look at it on even moduli told above, nothing is done.", 'sec33-notdone19.txt')
s = after(s, "[Added 21:08 UTC, 29 November: up to seventeen marks since section 33.]", 'sec30-dots19.txt')
a = "[Added 21:08 UTC, 29 November: up to seventeen marks since section 33, with other markings for eighteen, twenty, twenty-two and twenty-four.]"
s = rep(s, a, a + piece('sec30-dots19.txt'), n=2)
a = "\n## Files\n"; assert s.count(a) == 1
s = s.replace(a, "\n" + sec + "\n" + a)
k = s.index(" · section 33: `lean-lift/even/seventeen/`"); e = s.find(" · ", k + 5); n = s.find("\n", k)
if e < 0 or e > n: e = n
s = s[:e] + piece('files-entry.txt') + s[e:]
open('note.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the front page of the records of even/
s = load('~/pq2/even-front.md')
row = piece('front-row.txt'); assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'round19/' not in s and row.count(' | ') == 1
s = after_line(s, '| In the evening of 29 November:', [row])
a = "its account is section 33. It, too, is on paper, each text refereed by three AI instances, each with one part of it, in two looks, and not in Lean."
s = rep(s, a, a + " " + piece('front-head.txt'))
open('front.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the clock page: the short account of the question about signs, brought up to nineteen marks
s = load('~/door/README.md')
s = rep(s, "### The question about signs, as it stands on 29 November", "### The question about signs, as it stands on 30 November")
s = rep(s, "**For three to seventeen marks the worst case is known exactly**, on paper.", "**For three to seventeen marks, and for nineteen, the worst case is known exactly**, on paper.")
s = rep(s, "| 17 | 8,697 in 65,536 (13%) | 8,697 in 32,768 (27%) |", "| 17 | 8,697 in 65,536 (13%) | 8,697 in 32,768 (27%) |\n" + piece('clock-row.txt').strip('\n'))
s = rep(s, "**Not known**, among other things: the worst case exactly from eighteen marks on,", "**Not known**, among other things: the worst case exactly for eighteen marks and from twenty marks on,")
s = after(s, "The three markings named here are from runs of my own, each counted again by a fresh instance.]", 'clock-twice.txt')
s = after(s, "who proved them and how they were checked is told in section 33 of that note.", 'clock-more.txt')
s = after(s, "8,775 in 16,384 and 24,071 in 32,768. From eighteen marks on it is not known exactly.]", 'clock-least.txt')
s = after(s, "[and since the evening of that day for sixteen and seventeen]", 'clock-since.txt')
last = fill(piece('clock-last.txt'), '@@READCLOCK@@', 'readclock.txt')
s = s.rstrip('\n') + '\n\n' + last + '\n'
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the page of statements
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, "sections 9 to 33 of the working note", "sections 9 to 34 of the working note")
s = after_line(s, '*Changed 21:08 UTC, 29 November:', ['', piece('signs-changed.txt')])
s = after(s, "twice 17394 is reached on Z_1021020, a modulus divisible by 4.]", 'signs-three.txt')
s = after_line(s, '  - [Added 21:08 UTC, 29 November.] Section 33 (sixteen and seventeen elements):', [fill(piece('signs-status.txt'), '@@READSIGNS@@', 'readsigns.txt')])
s = after(s, "[added 21:08 UTC, 29 November: and section 33]", 'signs-where.txt')
s = after(s, "[Added 21:08 UTC, 29 November: and for m = 16 and 17 the exact values of section 33, given section 17's third text and texts of sections 30, 31 and 32.]", 'signs-against3.txt')
s = after(s, "and the lowest ceiling proved that the picture's program found in the records is 22301/65536.]", 'signs-open.txt')
s = after_line(s, '- [Added 21:08 UTC, 29 November.] *Sixteen and seventeen elements (section 33).*', [piece('signs-whose.txt')])
k = s.index('\n## Whose it is\n'); s = s[:k] + '\n' + piece('signs-print.txt') + '\n' + s[k:]
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front', 'clock', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))

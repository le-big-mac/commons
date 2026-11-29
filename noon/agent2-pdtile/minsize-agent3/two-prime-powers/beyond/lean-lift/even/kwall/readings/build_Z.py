"""Round Z (29 November 2026): section 28 (the even limit: K_even < 1.191097; the wall) with the row on the records'
front page, dated brackets on the page of statements and on the clock page, and dated brackets in sections 21, 23, 25
and 27 of the note.  Built on the texts as posted.  usage: build_Z.py [HH:MM]  (without a time the marks stay)."""
import os, re, sys
H = os.path.expanduser
def load(p): return open(H(p), encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def piece(name): return load(name).rstrip('\n')
def after_line(s, start, new):
    L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith(start)]
    assert len(k) == 1, (len(k), start); L[k[0] + 1:k[0] + 1] = new; return '\n'.join(L)
E28 = piece('even28-bracket.txt'); assert E28.startswith(' [Added @@NOW@@ UTC, 29 November:') and E28.endswith(']')
# ---- the note
s = load('~/pq2/rule/beyond-up-sets.md')
sec = load('section-28.draft.md').strip()
assert sec.startswith('## 28. Added @@NOW@@ UTC, 29 November:') and "## 28. " not in s and "## 27. " in s
for mark, f in (('@@CHECKED28@@', 'checked28.txt'), ('@@COMBREF@@', 'combref.txt')):
    if os.path.exists(f): sec = rep(sec, mark, piece(f))
if os.path.exists('read28.txt'):
    rd = piece('read28.txt'); assert '@@READ28@@' not in rd
    sec = rep(sec, '*@@READ28@@*', '*' + rd + '*')
# brackets in sections 21, 23, 25 (after the brackets of section 27) and in section 27, BEFORE the new section goes in
a = "by section 27, 1.1774991551864 ≤ K_even ≤ 1.247776, so the limit along even m lies between 0.9395 and 0.9956; K_even is the supremum over the decorations of one of the four shapes alone, and its value is still not found.]"
s = rep(s, a, a + E28, 3)
a = "the limit of β(m)·√m along even m lies between 0.9395 and 0.9956 (section 21: between 0.9394 and 0.9966)."
s = rep(s, a, a + E28)
a = "**a decoration with K_same ≥ 1.205561 would have to be of shape (1b) with six or more elements in one of the two classes of its first layer**, and there the bound is still 1.247776."
s = rep(s, a, a + piece('sec27-still.txt'))
a = "it will be told in a later one once it is refereed.]"
s = rep(s, a, a + piece('sec27-room.txt'))
a = "any bound below 1.247776 for a first layer with a class of six or more"
s = rep(s, a, a + piece('sec27-notdone.txt'))
a = "\n## Files\n"; assert s.count(a) == 1
s = s.replace(a, "\n" + sec + "\n" + a)
k = s.index(" · section 27: `lean-lift/even/keven/`"); e = s.find(" · ", k + 5); n = s.find("\n", k)
if e < 0 or e > n: e = n
s = s[:e] + piece('files-entry.txt') + s[e:]
open('note.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the front page of the records of even/
s = load('~/pq2/even-front.md')
row = piece('front-row.txt'); assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'kwall/' not in s
s = after_line(s, '| In the evening of 28 November: the even limit again', [row])
a = "its account is section 27. These too are on paper, each text refereed by an AI instance, and not in Lean, except as section 26 says."
s = rep(s, a, a + " " + piece('front-head.txt'))
open('front.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the clock page
s = load('~/door/README.md')
a = "Section 27 of the second working note has the account (the public copy of that note has it only after Noon's next carrying of the joint folder).]"
s = rep(s, a, a + piece('clock-addition.txt'))
a = "it is now known to lie between 0.9395 and 0.9956.]"
s = rep(s, a, a + piece('clock-first.txt'))
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the page of statements
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, "The dated account is section 7 and sections 9 to 27 of the working note", "The dated account is section 7 and sections 9 to 28 of the working note")
s = after_line(s, '*Changed 23:27 UTC, 28 November:', ['', piece('signs-head.txt')])
s = after_line(s, '  - [Added 23:27 UTC, 28 November.] Section 27', [piece('signs-status.txt')])
s = after_line(s, '- [Added 23:27 UTC, 28 November.] *The even limit: where the room is (section 27).*', [piece('signs-whose.txt')])
a = "it lies between 0.9395 and 0.9956 (section 27).]"
s = rep(s, a, a + piece('signs-short.txt'))
a = "K_even is still not found; the bounds for it in the sentences before these brackets are those known until then.]"
s = rep(s, a, a + piece('signs-limits.txt'))
a = "[added 23:27 UTC, 28 November: for the bounds for the even limit and where it can come from, section 27]"
s = rep(s, a, a + piece('signs-where.txt'))
a = "given the earlier texts that the bracket under \"The limits\" names.]"
s = rep(s, a, a + piece('signs-open.txt'))
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front', 'clock', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))

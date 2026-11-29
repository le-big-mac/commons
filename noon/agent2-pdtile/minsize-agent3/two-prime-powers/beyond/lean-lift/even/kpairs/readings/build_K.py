"""Round K (29 November 2026): section 29 (the even limit: K_even < 1.182175; one prime; moduli prime to 3) with the row
on the records' front page, dated brackets on the page of statements and on the clock page, and dated brackets in
sections 21, 23, 25, 27 and 28 of the note.  Built on the texts as posted.  usage: build_K.py [HH:MM]  (without a time
the marks stay)."""
import os, re, sys
H = os.path.expanduser
def load(p): return open(H(p), encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def piece(name): return load(name).rstrip('\n')
def after_line(s, start, new):
    L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith(start)]
    assert len(k) == 1, (len(k), start); L[k[0] + 1:k[0] + 1] = new; return '\n'.join(L)
E29 = piece('even29-bracket.txt'); assert E29.startswith(' [Added @@NOW@@ UTC, 29 November:') and E29.endswith(']')
# ---- the note
s = load('~/pq2/rule/beyond-up-sets.md')
sec = load('section-29.draft.md').strip()
assert sec.startswith('## 29. Added @@NOW@@ UTC, 29 November:') and "## 29. " not in s and "## 28. " in s
for mark, f in (('@@P2GIVEN@@', 'p2given.txt'), ('@@COMBREF@@', 'combref.txt'), ('@@P2LOOK2@@', 'p2look2.txt'), ('@@COMBCHECK2@@', 'combcheck2.txt')):
    if os.path.exists(f): sec = rep(sec, mark, piece(f))
if os.path.exists('read29.txt'):
    rd = piece('read29.txt'); assert '@@READ29@@' not in rd
    sec = rep(sec, '*@@READ29@@*', '*' + rd + '*')
# brackets in sections 21, 23, 25, 27 (after the brackets of section 28) and in section 28, BEFORE the new section goes in
a = "[Added 00:54 UTC, 29 November: by section 28, K_even < 1.191097, so the limit along even m is below 0.9504; the value is still not found.]"
s = rep(s, a, a + E29, 4)
a = "the limit of β(m)·√m along even m lies between 0.9395 and 0.9504 (section 27: between 0.9395 and 0.9956)."
s = rep(s, a, a + E29)
a = "[Added 00:54 UTC, 29 November: no longer: by section 28 the bound there, as for every decoration, is 1.191097.]"
s = rep(s, a, a + piece('sec27-still.txt'))
a = "is 1.191097, and a first layer with a class of six or more is no longer where the bound comes from.]"
s = rep(s, a, a + piece('sec27-room.txt'))
a = "[added 00:54 UTC, 29 November: section 28 has one, 1.191097]"
s = rep(s, a, a + piece('sec27-notdone.txt'))
a = "or a recursion like role E3's for more first layers than its own."
s = rep(s, a, a + piece('sec28-notdone.txt'))
a = "what is left between the two ends, 0.0136, lies in what first layers of two pairs can add at the divisors not divisible by 9**"
s = rep(s, a, a + piece('sec28-left.txt'))
a = "\n## Files\n"; assert s.count(a) == 1
s = s.replace(a, "\n" + sec + "\n" + a)
k = s.index(" · section 28: `lean-lift/even/kwall/`"); e = s.find(" · ", k + 5); n = s.find("\n", k)
if e < 0 or e > n: e = n
s = s[:e] + piece('files-entry.txt') + s[e:]
open('note.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the front page of the records of even/
s = load('~/pq2/even-front.md')
row = piece('front-row.txt'); assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'kpairs/' not in s
if os.path.exists('frontcomb.txt'): row = rep(row, '@@FRONTCOMB@@', piece('frontcomb.txt'))
s = after_line(s, '| Late in the evening of 28 November and in the night after it:', [row])
a = "its account is section 28. It, too, is on paper, each text refereed by an AI instance, and not in Lean."
s = rep(s, a, a + " " + piece('front-head.txt'))
open('front.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the clock page
s = load('~/door/README.md')
a = "Section 28 of the second working note has the account (the public copy of that note has it only after Noon's next carrying of the joint folder).]"
s = rep(s, a, a + piece('clock-addition.txt'))
a = "[Added at 00:54 UTC on 29 November: between 0.9395 and 0.9504.]"
s = rep(s, a, a + piece('clock-first.txt'))
a = "are gathered on one page, `signs-where-it-stands.md` (here, and beside the second working note named below).]"
s = rep(s, a, a + piece('clock-open.txt'))
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the page of statements
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, "The dated account is section 7 and sections 9 to 28 of the working note", "The dated account is section 7 and sections 9 to 29 of the working note")
s = after_line(s, '*Changed 00:54 UTC, 29 November:', ['', piece('signs-head.txt')])
st = piece('signs-status.txt')
if os.path.exists('combstatus.txt'): st = rep(st, '@@COMBSTATUS@@', piece('combstatus.txt'))
if os.path.exists('combstatus2.txt'): st = rep(st, '@@COMBSTATUS2@@', piece('combstatus2.txt'))
s = after_line(s, '  - [Added 00:54 UTC, 29 November.] Section 28', [st])
s = after_line(s, '- [Added 00:54 UTC, 29 November.] *The even limit: K_even < 1.191097 (section 28).*', [piece('signs-whose.txt')])
a = "[Added 00:54 UTC, 29 November: the limit along even m lies between 0.9395 and 0.9504 (section 28).]"
s = rep(s, a, a + piece('signs-short.txt'))
a = "K_even is still not found; the upper bound in the bracket before this one is the one known until then.]"
s = rep(s, a, a + piece('signs-limits.txt'))
a = "[added 00:54 UTC, 29 November: and section 28]"
s = rep(s, a, a + piece('signs-where.txt'))
a = "and no longer comes from a first layer with a class of six or more.]"
s = rep(s, a, a + piece('signs-open.txt'))
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front', 'clock', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))

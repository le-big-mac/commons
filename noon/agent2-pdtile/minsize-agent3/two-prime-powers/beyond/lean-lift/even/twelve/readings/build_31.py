"""Round 31 (29 November 2026): section 31 (twelve and thirteen elements exactly) with dated brackets in sections 17,
18, 21 and 30, a Files entry, a row on the records' front page, dated lines on the page of statements and on the clock
page.  Built on the texts as posted.  usage: build_31.py [HH:MM]  (without a time the marks stay)."""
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
sec = load('section-31.draft.md').strip()
assert sec.startswith('## 31. Added @@NOW@@ UTC, 29 November:') and "## 31. " not in s and "## 30. " in s
for mark, f in (('@@GIVEN@@', 'given.txt'), ('@@WHOSE@@', 'whose.txt')):
    sec = rep(sec, mark, piece(f))
if os.path.exists('read31.txt'):
    rd = piece('read31.txt'); assert '@@READ31@@' not in rd
    sec = rep(sec, '*@@READ31@@*', '*' + rd + '*')
s = after(s, "attained on Z_210, Z_90 and Z_2310. For twelve elements nothing is new.]", 'sec17-bracket.txt')
s = after(s, "[Added 09:34 UTC, 29 November: for m = 10 it holds, given section 17's third text: β(10) = 73/256 < 1/√10 (section 30).]", 'sec18-open.txt')
s = after(s, "(section 30: β(10) = 73/256 < 1/√10); for each given even m ≥ 12 it stays open.]", 'sec21-open.txt')
s = after(s, "the lowest ceiling proved for thirteen elements that the picture's program found in the records is 831/4096 (the table of section 17's first text).", 'sec30-nothing.txt')
s = after(s, "stand as records of their day. For even m ≥ 12 it is as open as it was.", 'sec30-above.txt')
s = after(s, "The picture page (`picture.html` beside the clock page) has its dots on the line up to eleven marks now", 'sec30-dots.txt')
s = after(s, "two fresh instances went out on twelve and on thirteen elements (my board of that time), and nothing of theirs is here.", 'sec30-notdone.txt')
a = "\n## Files\n"; assert s.count(a) == 1
s = s.replace(a, "\n" + sec + "\n" + a)
k = s.index(" · section 30: `lean-lift/even/nine/`"); e = s.find(" · ", k + 5); n = s.find("\n", k)
if e < 0 or e > n: e = n
s = s[:e] + piece('files-entry.txt') + s[e:]
open('note.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the front page of the records of even/
s = load('~/pq2/even-front.md')
row = piece('front-row.txt'); assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'twelve/' not in s and row.count(' | ') == 1
s = after_line(s, '| In the morning of 29 November:', [row])
a = "its account is section 30. It, too, is on paper, each text refereed by an AI instance, and not in Lean."
s = rep(s, a, a + " " + piece('front-head.txt'))
open('front.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the clock page
s = load('~/door/README.md')
s = after(s, "for odd numbers of marks from thirteen on, the better markings found. Section 30 of the second working note named below has the account.]", 'clock-short.txt')
s = after(s, "5 in 8, 55 in 128 and 85 in 128. From twelve marks on it is not known exactly.]", 'clock-least.txt')
s = after(s, "From twelve marks on it is still not proved for any given even number.]", 'clock-twelve.txt')
s = after(s, "[so it stood then; since 29 November it is known for nine, ten and eleven marks]", 'clock-then.txt')
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the page of statements
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, "The dated account is section 7 and sections 9 to 30 of the working note", "The dated account is section 7 and sections 9 to 31 of the working note")
s = after_line(s, '*Changed 09:34 UTC, 29 November:', ['', piece('signs-changed.txt')])
s = after(s, "gives when its single elements are shared as far as they can.]", 'signs-three.txt')
s = after_line(s, '  - [Added 09:34 UTC, 29 November.] Section 30 (nine, ten and eleven elements):', [piece('signs-status3.txt')])
s = after(s, "- *Where.* Section 17 [added 09:34 UTC, 29 November: and section 30]", 'signs-where.txt')
s = after(s, "β(10) = 73/256 < 1/√10 (section 30). It is open for each given even m ≥ 12.]", 'signs-below.txt')
s = after(s, "[Added 09:34 UTC, 29 November: for m = 9, 10 and 11 the exact values of section 30, given section 17's third text, are now the best proved.]", 'signs-against3.txt')
s = after(s, "(section 30: 73/256 < 1/√10); open for each given even m ≥ 12.]", 'signs-open10.txt')
s = after(s, "(not proved largest; the lowest ceiling proved that the picture's program found in the records is 831/4096).]", 'signs-open.txt')
s = after_line(s, '- [Added 09:34 UTC, 29 November.] *Nine, ten and eleven elements (section 30).*', [piece('signs-whose.txt')])
k = s.index('\n## Whose it is\n'); s = s[:k] + '\n' + piece('signs-print.txt') + '\n' + s[k:]
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front', 'clock', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))

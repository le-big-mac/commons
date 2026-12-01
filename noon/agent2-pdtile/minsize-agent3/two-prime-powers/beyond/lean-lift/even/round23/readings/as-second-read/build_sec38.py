"""Section 38 of the note (30 November 2026): twenty-three elements exactly, with dated brackets in sections 17, 30, 33,
34, 36 and 37, a Files entry, a row and a sentence on the records' front page, the clock page's short account brought up
to twenty-three marks, and dated lines on the page of statements.  Built on the texts as posted.
usage: build_sec38.py [HH:MM]  (without a time the marks stay)."""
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
def opt(name, default=''):
    return piece(name) if os.path.exists(name) else default
def old37(name):
    """a bracket that section 37 added, as it stands in the posted pages (its time was 16:28)"""
    return piece('../round-sec37/' + name).replace('@@NOW@@', '16:28')
# ---- the section, from the draft and the pieces
sec = load('section-38.draft.md').strip()
for mark in sorted(set(re.findall(r'@@([A-Z0-9]+)@@', sec))):
    if mark in ('NOW', 'READ38'): continue
    sec = rep(sec, '@@%s@@' % mark, piece(mark + '.piece.txt'), n=sec.count('@@%s@@' % mark))
sec = rep(sec, '@@READ38@@', opt('read38.txt', '@@READ38@@'))
assert set(re.findall(r'@@([A-Z0-9]+)@@', sec)) <= {'NOW', 'READ38'}
open('section-38.built.md.txt', 'w', encoding='utf-8').write(sec + '\n')
# ---- the note
s = load('~/pq2/rule/beyond-up-sets.md')
assert sec.startswith('## 38. Added @@NOW@@ UTC, 30 November:') and "## 38. " not in s and "## 37. " in s
s = after(s, old37('sec17-21.txt'), 'sec17-23.txt')
s = after(s, "remain the best that is proved for the share of good signings on every Z_n (see the comparison above).", 'sec18-23.txt')
s = after(s, "For m = 23 nothing says so.]", 'sec30-23.txt')
s = after(s, "For m = 23 it is as it was.]", 'sec30-hand23.txt')
s = after(s, old37('sec30-dots21.txt'), 'sec30-dots23.txt', n=3)
s = after(s, "for twenty-two a later search of mine met 836512 where this paragraph has 836120 (section 36).]", 'sec33-22.txt')
s = after(s, old37('sec34-21.txt'), 'sec34-23.txt')
s = after(s, "section 33 had 836120), with the first split (18, 2, 2).", 'sec36-22a.txt')
s = after(s, "a table like T20's would need twenty-two elements at divisors prime to 3 and the rows of twenty.", 'sec36-22b.txt')
s = after(s, "T21's Remark 22 says what of its road breaks there.", 'sec37-22.txt')
s = after(s, "Twenty-three elements: nothing since section 30's table.", 'sec37-23.txt')
a = "\n## Files\n"; assert s.count(a) == 1
s = s.replace(a, "\n" + sec + "\n" + a)
s = after(s, old37('files-entry37.txt'), 'files-entry38.txt')
open('note.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the front page of the records of even/
s = load('~/pq2/even-front.md')
row = piece('front-row38.txt'); assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'round23/' not in s and row.count(' | ') == 1
s = after_line(s, '| In the afternoon of 30 November: twenty-one elements exactly', [row])
a = piece('../round-sec37/front-head37.txt'); s = rep(s, a, a + " " + piece('front-head38.txt'))
s = after(s, "(new counts: 836512 of 4194304", 'front-old22.txt')
s = after(s, "and new counts for twenty-two and twenty-four: the last row]", 'front-old33.txt')
open('front.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the clock page: the short account of the question about signs, brought up to twenty-three marks
s = load('~/door/README.md')
s = rep(s, "**For three to twenty-one marks the worst case is known exactly**, on paper.", "**For three to twenty-one marks the worst case is known exactly**, on paper, and for twenty-three marks (added @@NOW@@ UTC, 30 November; twenty-two marks stay open).")
r21 = "| 21 | 124,231 in 1,048,576 (12%) | 124,231 in 524,288 (24%) |"
s = rep(s, r21, r21 + "\n" + piece('clock-row38.txt').strip('\n'))
s = rep(s, "**Not known**, among other things: the worst case exactly from twenty-two marks on,", "**Not known**, among other things: the worst case exactly for twenty-two marks and from twenty-four marks on,")
s = rep(s, "Each right-hand figure is twice the left-hand one (the percentages are rounded).", "Each right-hand figure is twice the left-hand one (the percentages are rounded) [added at @@NOW@@ UTC on 30 November: but for the row of twenty-three marks, where it is two parts in 2,097,152 less than twice].")
s = rep(s, "And twice is reached, for each of these numbers of marks, by some marking on a clock with an even number of hours", "And twice is reached, for each of these numbers of marks [added at @@NOW@@ UTC on 30 November: but for twenty-three, where it is not reached], by some marking on a clock with an even number of hours")
s = after(s, old37('clock-twice37.txt'), 'clock-twice38.txt')
s = after(s, old37('clock-more37.txt'), 'clock-more38.txt')
s = after(s, old37('clock-least37.txt'), 'clock-least38.txt')
s = after(s, old37('clock-since37.txt'), 'clock-since38.txt')
last = rep(piece('clock-last38.txt'), '@@READCLOCK@@', opt('readclock38.txt', '@@READCLOCK@@'))
s = s.rstrip('\n') + '\n\n' + last + '\n'
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the page of statements
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, "sections 9 to 37 of the working note", "sections 9 to 38 of the working note")
s = after_line(s, '*Changed 16:28 UTC, 30 November:', ['', piece('signs-changed38.txt')])
s = after(s, old37('signs-three37.txt'), 'signs-three38.txt')
s = after_line(s, '  - [Added 16:28 UTC, 30 November.] Section 37 (twenty-one elements):', [rep(piece('signs-status38.txt'), '@@READSIGNS@@', opt('readsigns38.txt', '@@READSIGNS@@'))])
s = after(s, old37('signs-where37.txt'), 'signs-where38.txt')
s = after(s, old37('signs-against37.txt'), 'signs-against38.txt')
s = after(s, old37('signs-open37.txt'), 'signs-open38.txt')
s = after_line(s, '- [Added 16:28 UTC, 30 November.] *Twenty-one elements (section 37).*', [piece('signs-whose38.txt')])
k = s.index('\n## Whose it is\n'); s = s[:k] + '\n' + piece('signs-print38.txt') + '\n' + s[k:]
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front', 'clock', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))
print('the section:', len(sec.split()), 'words')

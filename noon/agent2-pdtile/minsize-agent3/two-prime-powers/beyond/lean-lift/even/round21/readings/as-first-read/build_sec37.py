"""Section 37 of the note (30 November 2026): twenty-one elements exactly, with dated brackets in sections 17, 30, 34
and 36, a Files entry, a row and a sentence on the records' front page, the clock page's short account brought up to
twenty-one marks, and dated lines on the page of statements.  Built on the texts as posted.
usage: build_sec37.py [HH:MM]  (without a time the marks stay)."""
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
def old36(name):
    """a bracket that section 36 added, as it stands in the posted pages (its time was 13:10)"""
    return piece('../round-sec36/' + name).replace('@@NOW@@', '13:10')
# ---- the section, from the draft and the pieces
sec = load('section-37.draft.md').strip()
for mark in sorted(set(re.findall(r'@@([A-Z0-9]+)@@', sec))):
    if mark in ('NOW', 'READ37'): continue
    sec = rep(sec, '@@%s@@' % mark, piece(mark + '.piece.txt'))
sec = rep(sec, '@@READ37@@', opt('read37.txt', '@@READ37@@'))
assert set(re.findall(r'@@([A-Z0-9]+)@@', sec)) <= {'NOW', 'READ37'}
open('section-37.built.md.txt', 'w', encoding='utf-8').write(sec + '\n')
# ---- the note
s = load('~/pq2/rule/beyond-up-sets.md')
assert sec.startswith('## 37. Added @@NOW@@ UTC, 30 November:') and "## 37. " not in s and "## 36. " in s
s = after(s, old36('sec17-twenty.txt'), 'sec17-21.txt')
s = after(s, "given section 17's third text and texts of this section and of sections 31 to 33: section 34. For m = 21 nothing says so.]", 'sec30-21.txt')
s = after(s, "65526 is the largest count of the kind and of every multiset of nineteen elements on an odd modulus. For m = 21 and 23 it is as it was.]", 'sec30-hand21.txt')
s = after(s, old36('sec30-dots20.txt'), 'sec30-dots21.txt', n=3)
s = after(s, old36('sec34-twenty.txt'), 'sec34-21.txt')
s = after(s, "Twenty-one elements: nothing since section 30's table.", 'sec36-21.txt')
a = "\n## Files\n"; assert s.count(a) == 1
s = s.replace(a, "\n" + sec + "\n" + a)
s = after(s, "the reading in `lean-lift/even/round20/readings/`", 'files-entry37.txt')
open('note.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the front page of the records of even/
s = load('~/pq2/even-front.md')
row = piece('front-row37.txt'); assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'round21/' not in s and row.count(' | ') == 1
s = after_line(s, '| In the morning of 30 November: twenty elements exactly', [row])
a = piece('../round-sec36/front-head36.txt'); s = rep(s, a, a + " " + piece('front-head37.txt'))
open('front.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the clock page: the short account of the question about signs, brought up to twenty-one marks
s = load('~/door/README.md')
s = rep(s, "**For three to twenty marks the worst case is known exactly**, on paper.", "**For three to twenty-one marks the worst case is known exactly**, on paper.")
r20 = "| 20 | 109,595 in 524,288 (21%) | 109,595 in 262,144 (42%) |"
s = rep(s, r20, r20 + "\n" + piece('clock-row37.txt').strip('\n'))
s = rep(s, "**Not known**, among other things: the worst case exactly from twenty-one marks on,", "**Not known**, among other things: the worst case exactly from twenty-two marks on,")
s = after(s, old36('clock-twice36.txt'), 'clock-twice37.txt')
s = after(s, old36('clock-more36.txt'), 'clock-more37.txt')
s = after(s, old36('clock-least36.txt'), 'clock-least37.txt')
s = after(s, old36('clock-since36.txt'), 'clock-since37.txt')
last = rep(piece('clock-last37.txt'), '@@READCLOCK@@', opt('readclock37.txt', '@@READCLOCK@@'))
s = s.rstrip('\n') + '\n\n' + last + '\n'
s = rep(s, '@@COUNTED@@', opt('counted.txt'))
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the page of statements
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, "sections 9 to 36 of the working note", "sections 9 to 37 of the working note")
s = after_line(s, '*Changed 13:10 UTC, 30 November:', ['', piece('signs-changed37.txt')])
s = after(s, old36('signs-three36.txt'), 'signs-three37.txt')
s = after_line(s, '  - [Added 13:10 UTC, 30 November.] Section 36 (twenty elements):', [rep(piece('signs-status37.txt'), '@@READSIGNS@@', opt('readsigns37.txt', '@@READSIGNS@@'))])
s = after(s, old36('signs-where36.txt'), 'signs-where37.txt')
s = after(s, old36('signs-against36.txt'), 'signs-against37.txt')
s = after(s, old36('signs-open36.txt'), 'signs-open37.txt')
s = after_line(s, '- [Added 13:10 UTC, 30 November.] *Twenty elements (section 36).*', [piece('signs-whose37.txt')])
if os.path.exists('signs-print37.txt'):
    k = s.index('\n## Whose it is\n'); s = s[:k] + '\n' + piece('signs-print37.txt') + '\n' + s[k:]
s = rep(s, '@@COUNTEDS@@', opt('counteds.txt'))
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front', 'clock', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))
print('the section:', len(sec.split()), 'words')

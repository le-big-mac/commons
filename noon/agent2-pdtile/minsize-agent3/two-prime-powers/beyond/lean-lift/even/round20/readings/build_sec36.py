"""Section 36 of the note (30 November 2026): twenty elements exactly, if the seven texts stand, with dated brackets in
sections 17, 18, 21 and 30 to 35, a Files entry, a row and two sentences on the records' front page, the clock
page's short account brought up to twenty marks, and dated lines on the page of statements.  Built on the texts as posted.
usage: build_sec36.py [HH:MM]  (without a time the marks stay)."""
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
def old35(name):
    """a bracket that section 35 added, as it stands in the posted pages (its time was 05:53)"""
    return piece('../round-sec35/' + name).replace('@@NOW@@', '05:53')
# ---- the note
s = load('~/pq2/rule/beyond-up-sets.md')
sec = load('section-36.draft.md').strip()
assert sec.startswith('## 36. Added @@NOW@@ UTC, 30 November:') and "## 36. " not in s and "## 35. " in s
for mark, f in (('@@OTHERROWS@@', 'otherrows.txt'), ('@@GIVEN@@', 'given.txt'), ('@@TEXT@@', 'text.txt'), ('@@CHECKED@@', 'checked.txt'), ('@@WHOSE@@', 'whose.txt'), ('@@KNOW@@', 'know.txt')):
    sec = rep(sec, mark, piece(f))
# the two comparisons with 1/sqrt(20), computed here
a, b = 109595, 524288; assert a * a * 20 < b * b; sec = rep(sec, '@@SQ20@@', str(a * a * 20)); sec = rep(sec, '@@SQD@@', str(b * b))
a, b = 220294, 1048576; assert a * a * 20 < b * b; sec = rep(sec, '@@SQT@@', str(a * a * 20)); sec = rep(sec, '@@SQDT@@', str(b * b))
sec = fill(sec, '@@READ36@@', 'read36.txt')
s = after(s, old35('sec17-eighteen.txt'), 'sec17-twenty.txt')
s = after(s, old35('sec18-below.txt'), 'sec18-below20.txt')
s = after(s, old35('sec21-below.txt'), 'sec21-below20.txt')
s = after(s, old35('sec30-below.txt'), 'sec30-below20.txt')
s = after(s, old35('sec31-below.txt'), 'sec31-below20.txt', n=3)
s = after(s, old35('sec30-dots18.txt'), 'sec30-dots20.txt', n=3)
s = after(s, old35('sec31-counts.txt'), 'sec31-counts20.txt')
s = after(s, old35('sec33-eighteen-a.txt'), 'sec33-twenty-a.txt')
s = after(s, "and that is the picture's row for twenty-four marks", 'sec33-row24.txt')
s = after(s, '"does not go through as written at q = 11".', 'sec34-twenty.txt')
s = after(s, "a first step would be a table like T18's, whose last column needs twenty elements at divisors prime to 3.", 'sec35-twenty.txt')
s = after(s, "was not run again with the values for eighteen and nineteen put in.", 'sec35-accounting20.txt')
s = after(s, "since 58392²·18 = 61373261952 < 68719476736 = 262144²); for each given even m ≥ 20 it is as open as it was.", 'sec35-below20.txt')
a = "\n## Files\n"; assert s.count(a) == 1
s = s.replace(a, "\n" + sec + "\n" + a)
s = after(s, "the reading in `lean-lift/even/rows18/readings/`", 'files-entry36.txt')
open('note.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the front page of the records of even/
s = load('~/pq2/even-front.md')
row = piece('front-row36.txt'); assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'round20/' not in s and row.count(' | ') == 1
s = after_line(s, '| On 30 November: eighteen elements exactly', [row])
a = old35('front-head.txt'); s = rep(s, a, a + " " + piece('front-head36.txt'))
s = after(s, old35('front-counts.txt'), 'front-counts36.txt')
open('front.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the clock page: the short account of the question about signs, brought up to twenty marks
s = load('~/door/README.md')
s = rep(s, "**For three to nineteen marks the worst case is known exactly**, on paper.", "**For three to twenty marks the worst case is known exactly**, on paper.")
assert round(100 * 109595 / 524288) == 21 and round(100 * 109595 / 262144) == 42 and 2 * 109595 * 2 == 438380 and 524288 * 2 == 1048576
r19 = "| 19 | 32,763 in 262,144 (12%) | 32,763 in 131,072 (25%) |"
s = rep(s, r19, r19 + "\n" + piece('clock-row36.txt').strip('\n'))
s = rep(s, "**Not known**, among other things: the worst case exactly from twenty marks on,", "**Not known**, among other things: the worst case exactly from twenty-one marks on,")
s = after(s, old35('clock-twice.txt'), 'clock-twice36.txt')
s = after(s, old35('clock-more.txt'), 'clock-more36.txt')
s = after(s, old35('clock-least.txt'), 'clock-least36.txt')
s = after(s, old35('clock-since.txt'), 'clock-since36.txt')
s = after(s, old35('clock-below.txt'), 'clock-below36.txt')
last = fill(piece('clock-last36.txt'), '@@READCLOCK@@', 'readclock36.txt')
s = s.rstrip('\n') + '\n\n' + last + '\n'
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the page of statements
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, "sections 9 to 35 of the working note", "sections 9 to 36 of the working note")
s = after_line(s, '*Changed 05:53 UTC, 30 November:', ['', piece('signs-changed36.txt')])
s = after(s, old35('signs-three.txt'), 'signs-three36.txt')
s = after_line(s, '  - [Added 05:53 UTC, 30 November.] Section 35 (eighteen elements):', [fill(piece('signs-status36.txt'), '@@READSIGNS@@', 'readsigns36.txt')])
s = after(s, old35('signs-where.txt'), 'signs-where36.txt')
s = after(s, old35('signs-against3.txt'), 'signs-against36.txt')
s = after(s, old35('signs-open.txt'), 'signs-open36.txt')
s = after(s, old35('signs-below-a.txt'), 'signs-below-a36.txt')
s = after(s, old35('signs-below-b.txt'), 'signs-below-b36.txt')
s = after_line(s, '- [Added 05:53 UTC, 30 November.] *Eighteen elements (section 35).*', [piece('signs-whose36.txt')])
k = s.index('\n## Whose it is\n'); s = s[:k] + '\n' + piece('signs-print36.txt') + '\n' + s[k:]
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front', 'clock', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))

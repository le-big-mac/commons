"""Section 41 of the note (1 December 2026): twenty-two elements exactly, with dated brackets in sections 17, 18, 33, 36,
37 and 38 and at the three places where the sections on the picture say that twenty-two marks stay open, a Files entry,
a row and a sentence on the records' front page, the clock page's short account brought up to twenty-two marks, and dated
lines on the page of statements.  Built on the texts as posted.  The small pieces are in pieces41.md (one a line, under its name); each stands
once in its page.  usage: build_sec41.py [HH:MM]  (without a time the marks stay)."""
import os, re, sys
from fractions import Fraction as Fr
H = os.path.expanduser
def load(p): return open(H(p), encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def after(s, a, new, n=1):
    """append new right after the place(s) where the words a stand"""
    assert new and new not in s, new[:60]
    return rep(s, a, a + new, n)
def after_line(s, start, new):
    L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith(start)]
    assert len(k) == 1, (len(k), start); L[k[0] + 1:k[0] + 1] = new; return '\n'.join(L)
def opt(name, default):
    return load(name).rstrip('\n') if os.path.exists(name) else default
def old38(name):
    """a bracket that section 38 added, as it stands in the posted pages (its time was 21:32)"""
    t = load('../round-sec38/' + name).rstrip('\n'); assert t; return t.replace('@@NOW@@', '21:32')
# ---- numbers
assert Fr(836930, 4194304) == Fr(418465, 2097152) and 1 - 2 * Fr(418465, 2097152) == Fr(630111, 1048576) and 2 * 836930 == 1673860 and 187110 == 2 * 93555 == 2 * 3**5 * 5 * 7 * 11
X = max(x for x in range(447000, 447300) if x * x * 22 < 2097152**2); assert X * X * 22 < 2097152**2 < (X + 1)**2 * 22 and 418465 < X
assert round(100 * 418465 / 2097152) == 20 and round(100 * 418465 / 1048576) == 40 and abs(100 * 418465 / 1048576 - 39.9) < 0.1
def read_pieces():
    L = load('pieces41.md').split('\n'); P = {}
    for n, l in enumerate(L):
        if l.startswith('=== '): P[l[4:].strip()] = L[n + 1]
    return P
P = read_pieces(); assert len(P) == 35
for k in P:
    P[k] = P[k].replace('@@EVENELSE@@', opt('evenelse41.txt', '@@EVENELSE@@')).replace('@@EVENCLOCK@@', opt('evenclock41.txt', '@@EVENCLOCK@@')).replace('@@READCLOCK@@', opt('readclock41.txt', '@@READCLOCK@@')).replace('@@READSIGNS@@', opt('readsigns41.txt', '@@READSIGNS@@'))
assert format(X, ',') in P['clock-sqrt']
# ---- the section, from its program's draft
sec = load('section-41.draft.md').strip()
sec = rep(sec, '@@READ41@@', opt('read41.txt', '@@READ41@@'))
sec = rep(sec, '@@EVEN41@@', opt('even41.txt', '@@EVEN41@@'))
sec = rep(sec, '@@EVENWHOSE@@', opt('evenwhose41.txt', '@@EVENWHOSE@@'))
open('section-41.built.md.txt', 'w', encoding='utf-8').write(sec + '\n')
# ---- the note
s = load('~/pq2/rule/beyond-up-sets.md')
assert sec.startswith('## 41. Added @@NOW@@ UTC, 1 December:') and "## 41. " not in s and "## 40. " in s
s = after(s, old38('sec17-23.txt'), P['sec17'])
s = after(s, old38('sec18-23.txt'), P['sec18'])
s = after(s, old38('sec30-dots23.txt'), P['dots'], n=3)
s = after(s, old38('sec33-22.txt'), P['sec33'])
s = after(s, "for m = 20 it holds too, given section 17's third text and texts of sections 30 to 35: β(20) = 109595/524288 < 1/√20 (section 36).]", P['sqrt-18'])
s = after(s, "(section 36: β(20) = 109595/524288 < 1/√20); for each given even m ≥ 22 it stays open.]", P['sqrt-21'])
s = after(s, "(section 36). For each given even m ≥ 22 it is as open as it was.]", P['sqrt-30'])
s = after(s, "109595/524288 < 1/√20 (section 36); for each given even m ≥ 22 it is as open as it was.]", P['sqrt-rest'], n=4)
s = after(s, "since 220294²·20 = 970588928720 < 1099511627776 = 1048576²); for each given even m ≥ 22 it is as open as it was.", P['sqrt-36'])
s = after(s, old38('sec36-22a.txt'), P['sec36a'])
s = after(s, old38('sec36-22b.txt'), P['sec36b'])
s = after(s, old38('sec37-22.txt'), P['sec37'])
s = after(s, "Twenty-two elements, in between, stay open.", P['sec38a'])
s = after(s, "nothing says that 836930 is β(22).", P['sec38b'])
s = after(s, "T21's Remark 22 and N22's text say what is known of them.", P['sec38c'])
a = "\n## Files\n"; assert s.count(a) == 1
s = s.replace(a, "\n" + sec + "\n" + a)
s = after(s, load('../round-sec40/files-entry40.txt').rstrip('\n'), P['files'])
open('note.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the front page of the records of even/
s = load('~/pq2/even-front.md')
row = P['front-row']; assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'round22/' not in s and row.count(' | ') == 1
s = after_line(s, '| In the evening of 30 November: twenty-three elements exactly', [row])
s = after(s, load('../round-sec38/front-head38.txt').rstrip('\n'), P['front-head'])
s = after(s, load('../round-sec38/front-old22.txt').rstrip('\n'), P['front-old22'])
s = after(s, load('../round-sec38/front-old33.txt').rstrip('\n').replace('@@NOW@@', '21:32'), P['front-old33'])
open('front.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the clock page: the short account of the question about signs, brought up to twenty-two marks
s = load('~/door/README.md')
s = rep(s, "### The question about signs, as it stands on 30 November\n", "### The question about signs, as it stands on 1 December\n")
s = rep(s, "is kept word for word beside this page: `short-account-of-signs-as-it-stood-until-rewritten.md.txt`.*", "is kept word for word beside this page: `short-account-of-signs-as-it-stood-until-rewritten.md.txt`. Twenty-two marks were put in at @@NOW@@ UTC on 1 December; the last note on this page says where.*")
s = rep(s, "**For three to twenty-one marks and for twenty-three marks the worst case is known exactly**, on paper; twenty-two marks stay open.", "**For three to twenty-three marks the worst case is known exactly**, on paper (for twenty-two marks since 1 December).")
r21 = "| 21 | 124,231 in 1,048,576 (12%) | 124,231 in 524,288 (24%) |\n"
s = rep(s, r21, r21 + P['clock-row'] + "\n")
s = rep(s, "Up to twenty-one marks each right-hand figure is twice the left-hand one (the percentages are rounded).", "Up to twenty-two marks each right-hand figure is twice the left-hand one (the percentages are rounded).")
s = rep(s, "- **Three to sixteen marks, eighteen and twenty:** on a clock whose number of hours is twice an odd number (for sixteen marks a clock of 1,890 hours; for eighteen and for twenty marks a clock of 5,670 hours).", "- **Three to sixteen marks, eighteen, twenty and twenty-two:** on a clock whose number of hours is twice an odd number (for sixteen marks a clock of 1,890 hours; for eighteen and for twenty marks a clock of 5,670 hours; for twenty-two marks a clock of 187,110 hours).")
s = rep(s, "**Not known**, among other things: the worst case exactly for twenty-two marks and from twenty-four marks on,", "**Not known**, among other things: the worst case exactly from twenty-four marks on,")
s = rep(s, "36 for twenty, 37 for twenty-one and 38 for twenty-three.", "36 for twenty, 37 for twenty-one, 38 for twenty-three and 41 for twenty-two.")
s = after(s, "For twenty-two marks, and from twenty-four on, it is not known exactly.]", P['clock-good'])
s = after(s, "[and, in the evening of that day, for twenty-three]", P['clock-since'])
s = after(s, "and 1 divided by √20 is more than 117,234 in 524,288. From twenty-two marks on it is still not proved for any given even number.]", P['clock-sqrt'])
s = s.rstrip('\n') + '\n\n' + P['clock-last'].rstrip() + '\n'
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the page of statements
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, "sections 9 to 40 of the working note", "sections 9 to 41 of the working note")
s = after_line(s, '*Changed 00:19 UTC, 1 December: the second sharper form of statement 2 is accepted by Lean also', ['', P['signs-changed']])
s = after(s, old38('signs-three38.txt'), P['signs-three'])
s = after_line(s, '  - [Added 21:32 UTC, 30 November.] Section 38 (twenty-three elements):', [P['signs-status'].rstrip()])
s = after(s, old38('signs-where38.txt'), P['signs-where'])
s = after(s, "β(20) = 109595/524288 < 1/√20 (section 36). It is open for each given even m ≥ 22.]", P['signs-below'])
s = after(s, old38('signs-against38.txt'), P['signs-against'])
s = after(s, "(section 36: 109595/524288 < 1/√20); open for each given even m ≥ 22.]", P['signs-open-sqrt'])
s = after(s, old38('signs-open38.txt'), P['signs-open'])
s = after_line(s, '[Added 21:32 UTC, 30 November: for section 38, three quick searches of my own by words', ['', P['signs-print']])
s = after_line(s, '- [Added 21:32 UTC, 30 November.] *Twenty-three elements (section 38).*', [P['signs-whose']])
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front', 'clock', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))
print('the section:', len(sec.split()), 'words; the small pieces:', sum(len(v.split()) for v in P.values()), 'words in', len(P), 'pieces')

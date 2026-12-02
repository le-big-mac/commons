"""Section 47 of the note (2 December 2026): twenty-four elements, with dated brackets at the places of sections 17, 18,
21, 30 to 46 and of the sections on the picture that call twenty-four elements open, a Files entry, a row and a sentence
on the records' front page, the clock page's short account brought up to twenty-four marks, and dated lines on the page
of statements.  Built on the texts as posted; writes CANDIDATES in this folder and changes no page.  The small pieces are
in pieces47.md (one a line, under its name).  usage: build_sec47.py [HH:MM]  (without a time the marks stay)."""
import os, re, sys
from fractions import Fraction as Fr
H = os.path.expanduser
def load(p): return open(H(p), encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def after(s, a, new, n=1):
    assert new and new not in s, new[:60]; return rep(s, a, a + new, n)
def after_line(s, start, new):
    L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith(start)]
    assert len(k) == 1, (len(k), start); L[k[0] + 1:k[0] + 1] = new; return '\n'.join(L)
def opt(name, default): return load(name).rstrip('\n') if os.path.exists(name) else default
def pieces(path):
    L = load(path).split('\n'); P = {}
    for n, l in enumerate(L):
        if l.startswith('=== '): P[l[4:].strip()] = L[n + 1]
    return P
P41 = pieces('../round-sec41/pieces41.md'); P46 = pieces('../round-sec46/pieces46.md'); assert len(P41) == 35 and load('../round-sec41/posted-at.txt').strip()[:5] == '06:58' and load('../round-sec46/posted-at.txt').strip()[:5] == '06:33'
def old41(k):
    t = P41[k].replace('@@NOW@@', '06:58')
    for m, f in (('@@EVENELSE@@', 'evenelse41.txt'), ('@@EVENCLOCK@@', 'evenclock41.txt'), ('@@READCLOCK@@', 'readclock41.txt'), ('@@READSIGNS@@', 'readsigns41.txt')): t = t.replace(m, load('../round-sec41/' + f).rstrip('\n')) if m in t else t
    assert '@@' not in t, k; return t.rstrip('\n')
def old46(k): t = P46[k].replace('@@NOW@@', '06:33'); assert '@@' not in t, k; return t.rstrip('\n')
# ---- numbers
assert Fr(3206110, 16777216) == Fr(1603055, 8388608) and 1 - 2 * Fr(1603055, 8388608) == Fr(2591249, 4194304) and 2 * 3206110 == 6412220 and 935550 == 2 * 467775 == 2 * 3**5 * 5**2 * 7 * 11
X = max(x for x in range(1712000, 1712700) if x * x * 24 < 8388608**2); assert X == 1712317 and X * X * 24 < 8388608**2 < (X + 1)**2 * 24 and 1603055 < X
assert round(100 * 1603055 / 8388608) == 19 and round(100 * 1603055 / 4194304) == 38 and 2 * 236775 != 473548 and 2 * 1603055 == 3206110
J = re.sub(r'\s+', ' ', load('~/lean/lift-check/even/round24e/j24/result.final.md')).replace('**', '')
for x in ('a multiset with more than 3206024 bad signings has the first split (20,2,2) and is one full group (6,6,4,4,4) at a level of 5', 'So twelve final texts carry Theorem J24, not thirteen.'): assert x in J, x
P = pieces('pieces47.md'); assert len(P) == 40
for k in P:
    P[k] = P[k].replace('@@EVENELSE@@', opt('evenelse47.txt', '@@EVENELSE@@')).replace('@@EVENCLOCK@@', opt('evenclock47.txt', '@@EVENCLOCK@@')).replace('@@READCLOCK@@', opt('readclock47.txt', '@@READCLOCK@@'))
assert format(X, ',') in P['clock-sqrt']
# ---- the section, from its program's draft
sec = load('section-47.draft.md').strip()
sec = rep(sec, '@@READ47@@', opt('read47.txt', '@@READ47@@')); sec = rep(sec, '@@EVEN47@@', opt('even47.txt', '@@EVEN47@@'))
open('section-47.built.md.txt', 'w', encoding='utf-8').write(sec + '\n')
# ---- the note
s = load('~/pq2/rule/beyond-up-sets.md')
assert sec.startswith('## 47. Added @@NOW@@ UTC, 2 December:') and '## 47. ' not in s and '## 46. ' in s
s = after(s, old41('sec17'), P['sec17']); s = after(s, old41('sec18'), P['sec18']); s = after(s, old41('dots'), P['dots'], n=3)
s = after(s, old41('sqrt-18'), P['sqrt-18']); s = after(s, old41('sqrt-21'), P['sqrt-21']); s = after(s, old41('sqrt-30'), P['sqrt-30']); s = after(s, old41('sqrt-rest'), P['sqrt-rest'], n=4)
assert P['sqrt-36'] == P['sqrt-rest'] == P['sqrt-41']  # one wording at six places: the check 'not yet in the page' is made by the count below
s = rep(s, old41('sqrt-36'), old41('sqrt-36') + P['sqrt-36']); s = rep(s, '= 4194304²); for each given even m ≥ 24 it is as open as it was.', '= 4194304²); for each given even m ≥ 24 it is as open as it was.' + P['sqrt-41']); assert s.count(P['sqrt-rest']) == 6
s = after(s, 'With this the largest share is known for every number of elements from three to twenty-three.', P['upto-41'])
s = after(s, 'β(24) and the later values stay unknown', P['sec42a']); s = after(s, '**What is not done.** No theorem for twenty-four or beyond.', P['sec42b'])
s = after(s, 'I counted both again, exactly.', P['sec43']); s = after(s, 'they do not bound β(24) either.]', P['sec44'])
s = after(s, old46('sec45head'), P['sec45head2']); s = after(s, old46('sec45b'), P['sec45b2']); s = after(s, old46('sec45c'), P['sec45c2'])
s = after(s, 'Twenty-four elements and more.', P['sec41nd']); s = after(s, 'so nothing says that any count of this section or of section 42 is the largest for its size', P['sec43nd']); s = after(s, 'The long list of runs of section 45 is still going.', P['sec46c'])
s = after(s, 'The bound for β(24) does not change by this section: it needs the other rows.', P['sec46a']); s = after(s, '**What is not done.** β(24).', P['sec46b'])
a = '\n## Files\n'; assert s.count(a) == 1; s = s.replace(a, '\n' + sec + '\n' + a)
s = after(s, old46('files'), P['files'])
open('note.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the front page of the records of even/
s = load('~/pq2/even-front.md')
row = P['front-row']; assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'round24e/' not in s and row.count(' | ') == 1
s = after_line(s, '| In the night from 1 to 2 December: the main row of twenty-four elements closed on paper', [row])
s = after(s, old46('front-head'), P['front-head'])
open('front.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the clock page: the short account of the question about signs, brought up to twenty-four marks
s = load('~/door/README.md')
s = rep(s, '### The question about signs, as it stands on 1 December\n', '### The question about signs, as it stands on 2 December\n')
s = rep(s, 'Twenty-two marks were put in at 06:58 UTC on 1 December; the last note on this page says where.*', 'Twenty-two marks were put in at 06:58 UTC on 1 December and twenty-four marks at @@NOW@@ UTC on 2 December; the last two notes on this page say where.*')
s = rep(s, '**For three to twenty-three marks the worst case is known exactly**, on paper (for twenty-two marks since 1 December).', '**For three to twenty-four marks the worst case is known exactly**, on paper (for twenty-two marks since 1 December, for twenty-four since 2 December).')
r23 = '| 23 | 236,775 in 2,097,152 (11%) | 473,548 in 2,097,152 (23%) |\n'; s = rep(s, r23, r23 + P['clock-row'] + '\n')
s = rep(s, 'Up to twenty-two marks each right-hand figure is twice the left-hand one (the percentages are rounded).', 'Up to twenty-two marks and for twenty-four marks each right-hand figure is twice the left-hand one (the percentages are rounded).')
s = rep(s, '- **Three to sixteen marks, eighteen, twenty and twenty-two:** on a clock whose number of hours is twice an odd number (for sixteen marks a clock of 1,890 hours; for eighteen and for twenty marks a clock of 5,670 hours; for twenty-two marks a clock of 187,110 hours).',
        '- **Three to sixteen marks, eighteen, twenty, twenty-two and twenty-four:** on a clock whose number of hours is twice an odd number (for sixteen marks a clock of 1,890 hours; for eighteen and for twenty marks a clock of 5,670 hours; for twenty-two marks a clock of 187,110 hours; for twenty-four marks a clock of 935,550 hours).')
s = rep(s, '**Not known**, among other things: the worst case exactly from twenty-four marks on,', '**Not known**, among other things: the worst case exactly from twenty-five marks on,')
s = rep(s, '38 for twenty-three and 41 for twenty-two.', '38 for twenty-three, 41 for twenty-two, and 46 and 47 for twenty-four.')
s = after(s, old41('clock-good'), P['clock-good']); s = after(s, old41('clock-since'), P['clock-since']); s = after(s, old41('clock-sqrt'), P['clock-sqrt'])
s = s.rstrip('\n') + '\n\n' + P['clock-last'].rstrip() + '\n'
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the page of statements
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, 'sections 9 to 41 of the working note', 'sections 9 to 47 of the working note')
s = after_line(s, '*Changed 06:58 UTC, 1 December: the exact value for twenty-two elements', ['', P['signs-changed']])
s = after(s, old41('signs-three'), P['signs-three'])
s = after_line(s, '  - [Added 06:58 UTC, 1 December.] Section 41 (twenty-two elements):', [P['signs-status'].rstrip()])
s = after(s, old41('signs-where'), P['signs-where']); s = after(s, old41('signs-below'), P['signs-below']); s = after(s, old41('signs-against'), P['signs-against'])
s = after(s, old41('signs-open-sqrt'), P['signs-open-sqrt']); s = after(s, old41('signs-open'), P['signs-open'])
s = after_line(s, '[Added 06:58 UTC, 1 December: for section 41, three quick searches of my own by words', ['', P['signs-print']])
s = after_line(s, '- [Added 06:58 UTC, 1 December.] *Twenty-two elements (section 41).*', [P['signs-whose']])
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front', 'clock', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))
print('the section:', len(sec.split()), 'words; the small pieces:', sum(len(v.split()) for v in P.values()), 'words in', len(P), 'pieces')

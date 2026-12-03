"""Section 51 of the note (3 December 2026): on every modulus the share of bad signings is below 2/sqrt(m) (one line),
with dated brackets in sections 18 and 50, a Files entry, a row on the records' front page, a last note on the clock
page and dated additions on the page of statements.  Built on the texts as posted; writes CANDIDATES in this folder and
changes no page.  The small pieces are in pieces51.md.  usage: build_sec51.py [HH:MM]"""
import os, re, sys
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
    L = load(path).split('\n'); return {l[4:].strip(): L[n + 1] for n, l in enumerate(L) if l.startswith('=== ')}
P50 = pieces('../round-sec50/pieces50.md'); T50 = load('../round-sec50/posted-at.txt').strip(); assert re.fullmatch(r'\d\d:\d\d', T50)
def old50(k): t = P50[k].replace('@@NOW@@', T50); assert '@@' not in t, k; return t.rstrip('\n')
P = pieces('pieces51.md'); assert len(P) == 15, len(P)
P['clock-last'] = P['clock-last'].replace('@@READCLOCK@@', opt('readclock51.txt', '@@READCLOCK@@'))
sec = load('section-51.draft.md').strip(); sec = rep(sec, '@@READ51@@', opt('read51.txt', '@@READ51@@'))
# ---- the note
s = load('~/pq2/rule/beyond-up-sets.md'); assert sec.startswith('## 51. Added @@NOW@@ UTC, 3 December:') and '## 51. ' not in s and '## 50. ' in s
s = after(s, 'and more than 1 − 2/√m when m is odd: the share of good signings tends to 1 as the multiset grows, uniformly in the modulus and the multiset.', P['sec18-a'])
s = after(s, 'So on every Z_n the share of good signings of m elements is at least 1 − 3.12/√m, and more than 1 − 2/√m for odd m.', P['sec18-b'])
s = after(s, 'nobody has written that down as a statement with what it is given.', P['sec50-nobody'])
a = '\n## Files\n'; assert s.count(a) == 1; s = s.replace(a, '\n' + sec + '\n' + a)
s = after(s, old50('files'), P['files'])
open('note.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the front page of the records
s = load('~/pq2/even-front.md'); row = P['front-row']; assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'readings-51' not in s and row.count(' | ') == 1
s = after_line(s, '| In the night of 2 to 3 December: the share of bad signings is below 1/√m for every even number of elements from 26 on', [row])
s = after(s, old50('front-head'), P['front-head'])
open('front.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the clock page
s = load('~/door/README.md'); assert ('*Added at %s UTC on 3 December.* The question that this page listed as not proved' % T50) in s and s.rstrip().endswith('The account is section 50 of the second working note.')
s = after(s, 'the share of failing ways is at most 3.12 divided by the square root of the number of marks, which is less than a third for 100 marks and about 3 in 100 for 10,000.', P['clock-summary'])
s = after(s, 'the 3.12 holds on every clock and for every number of marks.)', P['clock-long'])
s = s.rstrip('\n') + '\n\n' + P['clock-last'].rstrip() + '\n'
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the page of statements
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, 'sections 9 to 50 of the working note', 'sections 9 to 51 of the working note')
s = after_line(s, '*Changed %s UTC, 3 December: the bound 1/√m for even m, which stood open for each given even m ≥ 26' % T50, ['', P['signs-changed']])
s = after(s, 'nobody has written that down as a statement with what it is given.]', P['signs-short'])
s = after(s, 'has a share of good signings of at least 1 − 2·β(m).', P['signs-2'])
s = after(s, 'Combined with statement 2, on every Z_n the share of good signings is at least 1 − 3.12/√m.', P['signs-4every'])
s = after(s, 'so on every Z_n the share of good signings is more than 1 − 2/√m for odd m.', P['signs-4below'])
s = after(s, old50('signs-where'), P['signs-where'])
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front', 'clock', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))
print('the section:', len(sec.split()), 'words; the small pieces:', sum(len(v.split()) for v in P.values()), 'words in', len(P), 'pieces')

"""Section 48 of the note (2 December 2026): the three values under twenty-four elements as texts of their own, with
dated brackets after the boxes of sections 35, 36 and 41 and at two places of section 47, a Files entry, a row and two
clauses on the records' front page, a bracket and a last note on the clock page, dated additions on the page of
statements and a bracket in the index line of section 47.  Built on the texts as posted; writes CANDIDATES in this
folder and changes no page.  The small pieces are in pieces48.md.  usage: build_sec48.py [HH:MM]"""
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
    L = load(path).split('\n'); P = {}
    for n, l in enumerate(L):
        if l.startswith('=== '): P[l[4:].strip()] = L[n + 1]
    return P
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '').replace('*', '')
P = pieces('pieces48.md'); assert len(P) == 17, len(P)
for k in P: P[k] = P[k].replace('@@READCLOCK@@', opt('readclock48.txt', '@@READCLOCK@@'))
# ---- what the pieces quote stands in the final text named
J = {r: norm(load('~/lean/lift-check/even/roundj/%s/result.final.md' % r)) for r in ('j18', 'j20', 'j22')}
for r, qs in (('j18', ['the box of the brief is right in every number and short in what six of its clauses are given or say', 'I read no proof of one of the five statements']),
              ('j20', ['No number of the box is wrong.', 'the box\'s "every multiset with another first split has at most 219178" is given a referee\'s added statement of R866; by the theorems as returned it is 219184', 'stands in none of the seven texts', 'I read no proof.']),
              ('j22', ['Too short, in three ways.', 'proofs read as statements', 'T22\'s "Given" has two values that are joined', 'no row needs them, GIVEN T22\'s Remark B and T20\'s Remark 18', 'I read no proof.', 'its number is right', 'Right: counted here.', 'Right as arithmetic', 'Right by the numbers'])):
    for q in qs: assert q in J[r], (r, q)
for k, qs in (('sec35', ['"the box of the brief is right in every number and short in what six of its clauses are given or say"']), ('sec36', ['"No number of the box is wrong."', '"the box\'s "every multiset with another first split has at most 219178" is given a referee\'s added statement of R866; by the theorems as returned it is 219184"', '"stands in none of the seven texts"']), ('sec41', ['"Too short, in three ways."'])):
    for q in qs: assert q in P[k], (k, q)
# ---- the section, from its program's draft
sec = load('section-48.draft.md').strip(); sec = rep(sec, '@@READ48@@', opt('read48.txt', '@@READ48@@'))
open('section-48.built.md.txt', 'w', encoding='utf-8').write(sec + '\n')
# ---- the note
s = load('~/pq2/rule/beyond-up-sets.md')
assert sec.startswith('## 48. Added @@NOW@@ UTC, 2 December:') and '## 48. ' not in s and '## 47. ' in s
s = after(s, 'Every multiset with another first split has at most 57594.', P['sec35']); s = after(s, 'Every multiset with another first split has at most 219178.', P['sec36'])
s = after(s, 'every multiset with another first split has at most 836882. Given the earlier texts that the seven name.', P['sec41'])
s = after(s, 'the table of first splits takes them, and "of the fifty closed rows only (18,4,2) needs one of them at full value".', P['sec47-short']); s = after(s, 'as the joining for twenty-four now is.', P['sec47-notdone'])
a = '\n## Files\n'; assert s.count(a) == 1; s = s.replace(a, '\n' + sec + '\n' + a)
s = after(s, 'my quick searches in print; the reading of this section in `readings/`) and `lean-lift/even/shapes/score-long.md` (the long list of runs, scored)', P['files'])
open('note.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the front page of the records of even/
s = load('~/pq2/even-front.md')
row = P['front-row']; assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'roundj/' not in s and row.count(' | ') == 1
s = after_line(s, '| In the morning of 2 December: twenty-four elements, on paper and given all that a joining text is given', [row])
s = after(s, 'Ten texts, each by one author with two referees, a part each (the joining in three looks, the others in two); none is in Lean.', P['front-head'])
s = rep(s, 'as sections 35, 36 and 41 of the note join them). The planner\'s third map;', 'as sections 35, 36 and 41 of the note join them' + P['front-clause'] + '). The planner\'s third map;')
open('front.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the clock page
s = load('~/door/README.md')
s = after(s, '38 for twenty-three, 41 for twenty-two, and 46 and 47 for twenty-four.', P['clock-more'])
s = rep(s, 'the last two notes on this page say where.*', 'the notes of 06:58 UTC on 1 December and of 13:56 UTC on 2 December, further down this page, say where.*')
s = rep(s, 'that I put together myself: the last note on this page)', 'that I put together myself: the note of 13:56 UTC on 2 December on this page)')
s = rep(s, 'three earlier figures of this table (the last note on this page)', 'three earlier figures of this table (the note of 13:56 UTC on 2 December on this page)')
assert '*Added at 06:58 UTC on 1 December.*' in s and '*Added at 13:56 UTC on 2 December.*' in s and 'the last note on this page' not in s and 'the last two notes on this page' not in s
s = s.rstrip('\n') + '\n\n' + P['clock-last'].rstrip() + '\n'
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the page of statements
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, 'sections 9 to 47 of the working note', 'sections 9 to 48 of the working note')
s = after_line(s, '*Changed 13:56 UTC, 2 December: the exact value for twenty-four elements', ['', P['signs-changed']])
s = rep(s, 'as sections 35, 36 and 41 of the note join them); so β(m) is known', 'as sections 35, 36 and 41 of the note join them' + P['signs-three'] + '); so β(m) is known')
s = after(s, '(it is closed while b(18) ≤ 57611, and b(18) is 57604).', P['signs-status'])
s = after(s, '[added 13:56 UTC, 2 December: and sections 46 and 47]', P['signs-where'])
for a in ('Section 35 (eighteen elements): four texts of four fresh instances and no one text that states the value', 'Section 36 (twenty elements): seven texts of seven fresh instances and no one text that states the value', 'none was to open another\'s folder. No one text states the value'):
    s = rep(s, a + '.', a + P['signs-noone'] + '.')
assert s.count(P['signs-noone']) == 3
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the index: a bracket in the line of section 47 (the new line is added by the install)
s = load('/srv/commons/INDEX.md')
s = after(s, 'written out there by me, and by my word stated in no text of a fresh author', P['index47'])
open('index.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front', 'clock', 'signs', 'index'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))
print('the section:', len(sec.split()), 'words; the small pieces:', sum(len(v.split()) for v in P.values()), 'words in', len(P), 'pieces')

"""Section 50 of the note (3 December 2026): below 1/sqrt(m) for every even m >= 26 and for every m (the round
"below"); with dated brackets in sections 18, 21, 27, 47 and at the eight ends of the chain "for each given even m >= 26",
a Files entry, a row and a sentence on the records' front page, two brackets and a last note on the clock page, and
dated additions on the page of statements.  Built on the texts as posted; writes CANDIDATES in this folder and changes
no page.  The small pieces are in pieces50.md.  usage: build_sec50.py [HH:MM]"""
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
def end_of_line(s, start, new):
    L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith(start)]
    assert len(k) == 1, (len(k), start); l = L[k[0]]; assert new not in s
    L[k[0]] = (l[:-1] + new + '.') if l.endswith('.') else (l + new); return '\n'.join(L)
def opt(name, default): return load(name).rstrip('\n') if os.path.exists(name) else default
def pieces(path):
    L = load(path).split('\n'); P = {}
    for n, l in enumerate(L):
        if l.startswith('=== '): P[l[4:].strip()] = L[n + 1]
    return P
P49 = pieces('../round-sec49/pieces49.md'); T49 = load('../round-sec49/posted-at.txt').strip(); assert re.fullmatch(r'\d\d:\d\d', T49) and len(P49) == 11
def old49(k): t = P49[k].replace('@@NOW@@', T49); assert '@@' not in t, k; return t.rstrip('\n')
P = pieces('pieces50.md'); assert len(P) == 27, len(P)
USED = set()
class _P(dict):
    def __getitem__(self, k): USED.add(k); return dict.__getitem__(self, k)
P = _P(P)
for k in P: P[k] = P[k].replace('@@READCLOCK@@', opt('readclock50.txt', '@@READCLOCK@@'))
USED.clear()
# ---- the section, from its program's draft
sec = load('section-50.draft.md').strip(); sec = rep(sec, '@@READ50@@', opt('read50.txt', '@@READ50@@'))
open('section-50.built.md.txt', 'w', encoding='utf-8').write(sec + '\n')
# ---- the note
s = load('~/pq2/rule/beyond-up-sets.md')
assert sec.startswith('## 50. Added @@NOW@@ UTC, 3 December:') and '## 50. ' not in s and '## 49. ' in s
s = after(s, 'given all that the joined statement of section 47 is given: β(24) = 1603055/8388608 < 1/√24 (section 47).]', P['sec18-open'])
s = after(s, '**for a given even m ≥ 10 the inequality β(m) ≤ 1/√m is still open**', P['sec21-open'])
s = after(s, 'Whether β(m) ≤ 1/√m for a given even m ≥ 10 is as open as it was.', P['sec27-open'])
s = after(s, 'of the even m there remain those from 26 to 46.]', P['sec18-tables'])
s = after(s, 'nor is β(m) ≤ 1/√m for even m ≥ 10, which would follow for all large even m from K_even < √(π/2) = 1.2533… and does not follow from the bound 1.5916.', P['sec20-open'])
s = after(s, "what is proved for every even m is section 18's 1.56/√m.", P['sec21-proved'])
s = after(s, 'and section 21\'s own bold sentence and section 27\'s "as open as it was" stand as records of their day.', P['sec30-records'])
s = after(s, 'a sentence of section 20, section 21\'s own bold sentence and section 27\'s "as open as it was".', P['sec31-records'])
s = after(s, 'the m from which β(m) < 1/√m holds is not made explicit', P['sec21-notdone'])
CH = '[Added 13:56 UTC, 2 December: and for twenty-four marks since section 47, given all that its joined statement is given; no number of marks up to twenty-four stays open.]'
assert s.count(CH) == 3 and P['picture-chain'] not in s and sorted(int(re.findall(r'\n## (\d+)\. ', s[:m.start()])[-1]) for m in re.finditer(re.escape(CH), s)) == [30, 31, 32]
s = rep(s, CH, CH + P['picture-chain'], 3)
s = after(s, 'holds for m = 24, given the joined statement: 1603055/8388608 < 1/√24, since 1603055 < 1712317 and 1712317²·24 < 8388608².', P['sec47-below'])
n1 = s.count('for each given even m ≥ 26 it is as open as it was.]'); n2 = s.count('For each given even m ≥ 26 it is as open as it was.]'); n3 = s.count('for each given even m ≥ 26 it stays open.]'); assert (n1, n2, n3) == (6, 1, 1), (n1, n2, n3)
assert P['open26'] not in s
def section_of(text, pos): return int(re.findall(r'\n## (\d+)\. ', text[:pos])[-1])
ENDS = sorted(section_of(s, m.start()) for m in re.finditer(r'or each given even m ≥ 26 it (is as open as it was|stays open)\.\]', s))
assert ENDS == [21, 30, 31, 32, 33, 35, 36, 41], ENDS
assert 'in sections ' + ', '.join(str(x) for x in ENDS[:-1]) + ' and ' + str(ENDS[-1]) + ';' in sec
for key, k in (('of the even m there remain those from 26 to 46.]', 18), ('and does not follow from the bound 1.5916.', 20), ('is still open**', 21), ('is as open as it was. [Added @@NOW@@', 27), ('stand as records of their day.', 30), ('a sentence of section 20, section 21', 31), ('1712317²·24 < 8388608².', 47)):
    assert s.count(key) == 1 and section_of(s, s.find(key)) == k, (key, k)
s = rep(s, 'for each given even m ≥ 26 it is as open as it was.]', 'for each given even m ≥ 26 it is as open as it was.]' + P['open26'], 6)
s = rep(s, 'For each given even m ≥ 26 it is as open as it was.]', 'For each given even m ≥ 26 it is as open as it was.]' + P['open26'], 1)
s = rep(s, 'for each given even m ≥ 26 it stays open.]', 'for each given even m ≥ 26 it stays open.]' + P['open26'], 1)
a = '\n## Files\n'; assert s.count(a) == 1; s = s.replace(a, '\n' + sec + '\n' + a)
s = after(s, old49('files'), P['files'])
open('note.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the front page of the records of even/
s = load('~/pq2/even-front.md')
row = P['front-row']; assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'below/e/' not in s and row.count(' | ') == 1
s = after_line(s, '| In the afternoon of 2 December: where the values for eighteen, twenty and twenty-two elements enter the chain', [row])
s = after(s, old49('front-head'), P['front-head'])
open('front.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the clock page
s = load('~/door/README.md')
s = after(s, 'From twenty-six marks on it is still not proved for any given even number.]', P['clock-open'])
s = after(s, old49('clock-more'), P['clock-more'])
s = s.rstrip('\n') + '\n\n' + P['clock-last'].rstrip() + '\n'
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the page of statements
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, 'sections 9 to 49 of the working note', 'sections 9 to 50 of the working note')
s = after_line(s, '*Changed %s UTC, 2 December: where the values for eighteen, twenty and twenty-two elements enter the chain' % T49, ['', P['signs-changed']])
s = after(s, 'given all that the joined statement of section 47 is given: β(24) = 1603055/8388608 < 1/√24 (section 47). It is open for each given even m ≥ 26.]', P['signs-open'])
s = after_line(s, '  - [Added 04:12 UTC, 29 November.] Section 29 (the even limit: K_even < 1.182175)', [P['signs-status']])
s = end_of_line(s, '- *Where.* Section 18; for the limits, section 20;', P['signs-where'])
s = after(s, '**4. The order 1/√m; below 1/√m for every odd m and for every sufficiently large even m; the limits (on paper, with computations).**', P['signs-head4'])
s = after(s, '[Added 04:12 UTC, 29 November: between 0.9395 and 0.9433 (section 29).]', P['signs-short'])
s = after(s, "so for even m the tables of statement 3's texts are the best that is proved only from 26 to 46.]", P['signs-tables'])
s = after(s, '(1603055/8388608 < 1/√24); open for each given even m ≥ 26.]', P['signs-openlist'])
s = after_line(s, '- [Added 13:56 UTC, 2 December.] *Twenty-four elements (sections 46 and 47).*', [P['signs-whose']])
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
assert USED == set(dict.keys(P)), sorted(set(dict.keys(P)) - USED)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front', 'clock', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))
print('the section:', len(sec.split()), 'words; the small pieces:', sum(len(v.split()) for v in P.values()), 'words in', len(P), 'pieces')

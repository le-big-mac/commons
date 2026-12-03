"""Section 51 after its reader's report: the reader's 21 Old/New pairs, taken word for word by program from the report
(findings-reader.json); the new pieces that its findings 2, 11 and 16 ask for; and what I changed besides, written to
my-own-changes.txt.  Every record that a new wording cites is asserted.  Files are written only at the end.  Run once."""
import io, json, os, re
W = json.load(open('findings-reader.json')); assert len(W) == 21 and all(len(p['where']) == 1 and p['where'][0][1] == 1 for p in W)
H = os.path.expanduser; TXT = {}; done = []; mine = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '')
def rec(p): return norm(io.open(H(p), encoding='utf-8').read())
assert 'With one further given, Corollary U of that brief (not opened), every modulus follows: bad share at most 2·β(m) < 2/√m.' in rec('~/lean/lift-check/even/below/report-referee-eb.md')
note = rec('~/pq2/rule/beyond-up-sets.md'); clock = io.open(H('~/door/README.md'), encoding='utf-8').read(); signs = rec('~/pq2/rule/signs-where-it-stands.md'); e = rec('~/lean/lift-check/even/below/e/result.final.md')
for q in ('Then every multiset of m elements on every Z_n has a share of good signings of at least 1 − 2·β(m).', 'that is, at most 12 · 2^m/√m bad signings', 'Not all eleven stand under the joined statements.', 'where section 18 has a bad share of at most 3.12/√m for every Z_n', 'and so at most 3.12/√m on every Z_n'): assert q in note, q
for q in ('the share of failing ways is at most 3.12 divided by the square root of the number of marks, which is less than a third for 100 marks and about 3 in 100 for 10,000.', 'the 3.12 holds on every clock and for every number of marks.)', 'and less than 2 divided by √m when the number of marks is odd', 'and so below 2 divided by √m on every clock'): assert clock.count(q) == 1, q
for q in ('as it is for m = 3, …, 8', 'for m = 9, 10 and 11 both are answered', 'for m = 12 and 13 both are answered too', '1.6/√m where 4 has 3.12/√m'): assert q in signs, q
for k in (18, 19, 20, 21, 22, 24): assert 'the least share of good signings on all Z_n is 1 − 2·β(%d)' % k in signs
assert 'For every odd m, β(m)·√m < 0.598414 by the first way' in e and abs(2 * 0.598414 - 1.196828) < 1e-12 and 1.8723 < 1603055 / 4194304 * 24 ** 0.5 < 1.8724 and 1 - 2 / 10 == 0.8
for i, pr in enumerate(W):
    f = pr['where'][0][0]; old, new = pr['old'], pr['new']; ch = ''
    if i == 4:
        new = 'the clock page has one more last note and two brackets, in its summary ("How many ways are good") and under "The long run";'; ch = ' WITH BOTH BRACKETS NAMED (the second is the one that the reader offered)'
    rep(f, old, new, 'pair %d (%s, finding %s)%s' % (i, pr['kind'], pr['name'], ch))
# ---- new pieces (the reader's findings 2, 11, 16), and what I add
P = 'pieces51.md'; load(P)
a = "=== sec18-b\n [Added @@NOW@@ UTC, 3 December: more than 1 − 2/√m for every m, given the texts that the joining text of section 50 names (section 51).]"
b = "=== sec18-b\n [Added @@NOW@@ UTC, 3 December: more than 1 − 2/√m for every m, given the texts that the joining text of section 50 names (section 51); that is more than 0.80 for 100 elements and more than 0.98 for 10,000, where the next sentence, which is of the 3.12, has 0.68 and 0.96.]"
rep(P, a, b, 'the reader\'s finding 11 (OFFERED), its wording, in the piece sec18-b only')
TXT[P] = TXT[P].rstrip('\n') + '''

=== clock-summary
 [Added at @@NOW@@ UTC on 3 December: since this morning 2 stands in the place of the 3.12, on paper: below 2 divided by that square root, which is less than a fifth for 100 marks and less than 2 in 100 for 10,000 (the last note of this page).]

=== clock-long
 [Added at @@NOW@@ UTC on 3 December: and so does the 2 that has taken its place.]

=== signs-where
 [added @@NOW@@ UTC, 3 December: on every Z_n for every m, section 51]

=== front-head
 The row after that is one line of the morning of 3 December, which carries it to every modulus (section 51).
'''
done.append('%s: the reader\'s finding 2 (REQUIRED: the piece clock-summary, its wording; OFFERED: the piece clock-long, its wording); MINE: the pieces signs-where and front-head (finding 16, without wordings)' % P)
mine.append('Two new pieces of my own wording, for places that the reader named without a wording (its finding 16): at the "Where" of statement 4 of the page of statements, " [added … 3 December: on every Z_n for every m, section 51]"; and in the head of the records\' front page, "The row after that is one line of the morning of 3 December, which carries it to every modulus (section 51)."')
S = 'section-51.draft.md'
a = 'the front page of the records has a row.'; b = 'the front page of the records has a row and a sentence in its head. Sentences that name the 3.12 as the bound of their day have no bracket: in sections 19 and 22, under "What 5 and 6 are of statements 3 and 4" on the page of statements, and in dated paragraphs of the clock page.'
rep(S, a, b, 'MINE: what has no bracket (the reader\'s finding 16)'); mine.append('"What it changes above" ends its list: %s' % b)
a = 'The page of statements has brackets under "In short", at the consequence of statement 2 and under statement 4 in two places;'; b = 'The page of statements has brackets under "In short", at the consequence of statement 2 and under statement 4 in three places ("For every m", "Below 1/√m", "Where");'
rep(S, a, b, 'MINE: the third place under statement 4'); mine.append('"What it changes above": "under statement 4 in three places ("For every m", "Below 1/√m", "Where")" for "in two places".')
a = 'under statement 4 ("For every m", "Below 1/√m"); and "sections 9 to 51"'; b = 'under statement 4 ("For every m", "Below 1/√m", "Where"); and "sections 9 to 51"'
rep(P, a, b, 'MINE: "Where" in the page of statements\' line of changed places')
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
io.open('my-own-changes.txt', 'w', encoding='utf-8').write('What I changed or added myself after the reading of section 51 (agent3, 3 December 2026; written by apply_reading.py). Nobody has read these as made.\n\n' + '\n\n'.join('%d. %s' % (i + 1, m) for i, m in enumerate(mine)) + '\n\nPair 4 of the reader ("the clock page has one more last note and a bracket in its summary") names both brackets, since the offered one is made too. The pieces are 15 now (11 as read; clock-summary and clock-long in the reader\'s wording; signs-where and front-head in mine).\n')
print('\n'.join(done)); print(len(done), 'lines;', len(mine), 'items of mine')

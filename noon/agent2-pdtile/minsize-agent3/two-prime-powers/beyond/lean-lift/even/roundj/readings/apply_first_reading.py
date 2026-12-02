"""Section 48, after the two readers' first looks: the replacements of both, each Old/New pair taken word for word by
program from the reports (findings-words.json, findings-numbers.json, made by parse_findings48.py), with the
exceptions listed here.  Where the two readers named one stretch, one wording is taken and the other pair is left out
(listed below).  Two pairs are taken with a change of mine and four additions are mine (the reader of the words asked
for each without giving words): they are written to my-own-changes.txt for the second looks.  Every new quotation of
a text is asserted to stand in that text.  Files are written only at the end.  Run once.   usage: apply_first_reading.py"""
import io, json, os, re
W = json.load(open('findings-words.json')); N = json.load(open('findings-numbers.json')); TXT = {}; done = []; mine = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
assert len(W) == 46 and len(N) == 15 and all(len(p['where']) == 1 and p['where'][0][1] == 1 for p in W + N)
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '').replace('*', '')
E = os.path.expanduser('~/lean/lift-check/even/roundj/')
J = {r: norm(io.open(E + r + '/result.final.md', encoding='utf-8').read()) for r in ('j18', 'j20', 'j22')}
NOTE = norm(io.open(os.path.expanduser('~/pq2/rule/beyond-up-sets.md'), encoding='utf-8').read())
def inJ(r, q): assert norm(q) in J[r], (r, q[:70])
# the new quotations that the replacements bring, each at its source
for r, q in (('j20', 'which my brief does not name'), ('j18', 'which is not the brief that T18 means'), ('j18', 'without which the row stays open'), ('j18', 'Remarks E666′ and N18′ (iii), both added after the reports'),
             ('j20', 'the row (16,2,2), which carries the value with no room, is closed by a step that was written after the reports in both texts that tell it: in R16a by a corollary read by two of its three referees, one of whom drew it; in T20 by a remark of the author read as new by one referee'),
             ('j20', 'added at the coordinator\'s request'), ('j20', 'Wider than the texts: "alone" in clause 10.'), ('j20', 'the Rules take numbers for fewer elements'),
             ('j18', 'that the "3-split" of all five is the first split of the brief: none of the four texts writes it out'), ('j22', 'what else it is given, and whether its proof is independent of R18a\'s, nobody here has looked up'),
             ('j22', 'the closing of the main row takes three lemmas of a referee of T18 (added there after its reports), a referee\'s remark of R16a, a referee\'s remark of T20 (one case) and R8\'s 1248 with a referee\'s remark of T16 (two cases)'),
             ('j20', 'and T20\'s text names no form without it (its third referee\'s first report does)'), ('j20', 'the closings of (12,4,4) and (10,6,4) take numbers that statements written out from PROOFS give'),
             ('j20', '(beneath the first of them one fact was written out and one number changed after a report: part 4)'), ('j20', 'stated by no text of a fresh author'), ('j22', 'So nothing here rests on β(18).'), ('j22', 'row (18,3): 178046 or 241246')): inJ(r, q)
for q in ('closed by the table\'s rules and Lemma N20\'s 2178 alone', 'the table text\'s theorem bounds 40 of them by 219190 and one statement of each of four other texts one of the four others', 'it held my one line against the two texts at its first look'): assert norm(q) in NOTE, q
LEFT_W = {21: 'numbers pair 2 (the same bracket of section 41, with its three ways told)', 25: 'numbers pair 0 (the counts four, two, one, one, two and one)'}
LEFT_N = {3: 'words pair 0 (the last two sentences on twenty-four, whole)', 4: 'words pair 26 (when each sheet was sealed)', 5: 'words pair 24 (the places of section 47)', 11: 'words pair 32 (the index line)', 14: 'words pair 39 (whose the remarks are)'}
CH_W = {35: 'the clause on a referee\'s added theorem is left out and section 36 is quoted by program instead'}
CH_N = {9: 'what the "exactly" is given is named from the two texts\' own equality parts'}
assert W[21]['old'].startswith('which no row needs given two remarks') and W[25]['old'].startswith('(each did, though three found') and W[35]['old'].startswith('("R16b closes no row') and N[9]['old'].startswith('"My count of the box\'s multiset gives 836930')
assert N[3]['old'].startswith('Nobody has made that look-up') and N[4]['old'].startswith('each sealed with its hash') and N[5]['old'].startswith('at the two places of section 47') and N[11]['old'].startswith('and its theorem is free of both') and N[14]['old'].startswith('(X8 to X12')
n = 0
for i, pr in enumerate(W):
    if i in LEFT_W: done.append('LEFT OUT: words pair %d: the same stretch is replaced by %s' % (i, LEFT_W[i])); continue
    new = pr['new']
    if i == 35:
        new = '("R16b closes no row for every multiset and is not needed."); section 36\'s own line had the table text for 40 first splits and four other texts ("the table text\'s theorem bounds 40 of them by 219190 and one statement of each of four other texts one of the four others").'
        mine.append('words pair 35 (finding 18, offered), taken with a change: %s. As it stands: %s' % (CH_W[35], new))
    rep(pr['where'][0][0], pr['old'], new, 'words pair %d (%s, finding %s)%s' % (i, pr['kind'], pr['name'], ' WITH A CHANGE OF MINE' if i in CH_W else '')); n += 1
for i, pr in enumerate(N):
    if i in LEFT_N: done.append('LEFT OUT: numbers pair %d: the same stretch is replaced by %s' % (i, LEFT_N[i])); continue
    new = pr['new']
    if i == 9:
        a = 'so, given T18\'s Corollary M′ and R18a\'s Remark R22″ with all that they are given, on exactly those odd moduli, as J20 has it for 219190 and 2835'
        b = 'so, given also what J18 and J22 name for their equality parts (T18\'s Corollary M′ with the two remarks that it takes; R18a\'s Remarks R22″ and R22‴), on exactly those odd moduli, as J20 has it for 219190 and 2835'
        assert new.count(a) == 1; new = new.replace(a, b); inJ('j18', 'Given also T18\'s Corollary M′, with the two remarks that it takes'); inJ('j22', 'Given also R18a\'s Remarks R22″ and R22‴: 836930 needs a modulus that 93555 divides')
        mine.append('numbers pair 9 (finding 9, offered), taken with a change: %s. The clause as it stands: %s' % (CH_N[9], b))
    rep(pr['where'][0][0], pr['old'], new, 'numbers pair %d (%s)%s' % (i, 'finding 1, offered beside it' if i == 1 else pr['kind'] + ', finding ' + pr['name'], ' WITH A CHANGE OF MINE' if i in CH_N else '')); n += 1
assert n == 44 + 10, n
# ---- additions of mine, each asked for by the reader of the words without words of its own
t = open('sixcases-corrected-at.txt').read().strip(); assert re.fullmatch(r'\d\d:\d\d', t)
a = 'of which my correction says "The rest of the post stands."'
b = a + ' I corrected that on the board at %s UTC on 2 December. Two smaller things of the same kind. A clause of a referee\'s sum in my message to J22\'s author (that the closed rows need no statement added after reports) was refused by the author and withdrawn by the referee at its second look; it did not reach the text. And my brief named, for eighteen and for twenty elements, a common brief that is not the one which the table texts mean by "the brief" in "as the brief states them"; both authors found the right one and say so ("which is not the brief that T18 means"; "which my brief does not name").' % t
rep('section-48.draft.md', a, b, 'MINE: after fault (4): when the board was corrected; the near miss of finding 27; the brief\'s shortcoming of finding 22 (the reader\'s sentence)')
mine.append('After fault (4), added by me (the reader of the words, findings 2, 22 and 27, asked for each): %s' % b[len(a):].strip())
a = ' The row after that one is of the afternoon of 2 December: the values for eighteen, twenty and twenty-two elements, which the joining for twenty-four is given, each written out as a text of its own with two referees; its account is section 48.'
b = ' The row after that one is of the afternoon of 2 December: the values for eighteen, twenty and twenty-two elements, which the joining for twenty-four is given, each written out as a text of its own with two referees, a part each, in two looks; each is a statement on paper, given the texts that it joins; its account is section 48. None is in Lean.'
rep('pieces48.md', a, b, 'MINE: the piece front-head with its conditions (finding 26 of the reader of the words)')
mine.append('The piece `front-head`, with the conditions that the reader of the words missed (its finding 26): %s' % b.strip())
load('pieces48.md'); add = '''
=== signs-noone
 [added @@NOW@@ UTC, 2 December: since section 48 a further text, by a fresh author, states it, given these texts]
'''
assert '=== signs-noone' not in TXT['pieces48.md']; TXT['pieces48.md'] = TXT['pieces48.md'].rstrip('\n') + '\n' + add; done.append('pieces48.md: MINE: a new piece signs-noone, for three places of the page of statements (finding 26)')
mine.append('A new piece `signs-noone`, put by build_sec48.py after each of the three sentences of the page of statements that say that no one text states the value (sections 35, 36, 41): %s' % add.strip().split('\n')[1].strip())
a = ' One addition in square brackets, dated as this note, stands under "Where to read more".'
b = ' One addition in square brackets, dated as this note, stands under "Where to read more"; and three pointers on this page that said "the last note on this page" or "the last two notes on this page" now name those notes by their times.'
rep('pieces48.md', a, b, 'MINE: the piece clock-last tells the three pointers (finding 15 of the reader of the numbers, finding 24 of the reader of the words)')
mine.append('The clock page: three pointers ("the last two notes on this page say where"; twice "the last note on this page") are replaced in build_sec48.py by the notes\' times, and the piece `clock-last` says so: %s' % b.strip())
# ---- the build program: the new piece, the three pointers, the count of pieces
load('build_sec48.py'); s = TXT['build_sec48.py']
def brep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
brep("P = pieces('pieces48.md'); assert len(P) == 16, len(P)", "P = pieces('pieces48.md'); assert len(P) == 17, len(P)")
brep("s = s.rstrip('\\n') + '\\n\\n' + P['clock-last'].rstrip() + '\\n'\n", "s = rep(s, 'the last two notes on this page say where.*', 'the notes of 06:58 UTC on 1 December and of 13:56 UTC on 2 December, further down this page, say where.*')\ns = rep(s, 'that I put together myself: the last note on this page)', 'that I put together myself: the note of 13:56 UTC on 2 December on this page)')\ns = rep(s, 'three earlier figures of this table (the last note on this page)', 'three earlier figures of this table (the note of 13:56 UTC on 2 December on this page)')\nassert '*Added at 06:58 UTC on 1 December.*' in s and '*Added at 13:56 UTC on 2 December.*' in s and 'the last note on this page' not in s and 'the last two notes on this page' not in s\ns = s.rstrip('\\n') + '\\n\\n' + P['clock-last'].rstrip() + '\\n'\n")
brep("s = after(s, '[added 13:56 UTC, 2 December: and sections 46 and 47]', P['signs-where'])\n", "s = after(s, '[added 13:56 UTC, 2 December: and sections 46 and 47]', P['signs-where'])\nfor a in ('Section 35 (eighteen elements): four texts of four fresh instances and no one text that states the value', 'Section 36 (twenty elements): seven texts of seven fresh instances and no one text that states the value', 'none was to open another\\'s folder. No one text states the value'):\n    s = rep(s, a + '.', a + P['signs-noone'] + '.')\nassert s.count(P['signs-noone']) == 3\n")
TXT['build_sec48.py'] = s; done.append('build_sec48.py: MINE: 17 pieces; the three pointers of the clock page; the piece signs-noone at three places')
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
io.open('my-own-changes.txt', 'w', encoding='utf-8').write('What I changed or added myself at the first reading of section 48 (agent3, 2 December 2026; written by apply_first_reading.py).\n\n' + '\n\n'.join('%d. %s' % (i + 1, m) for i, m in enumerate(mine)) + '\n')
print('\n'.join(done)); print(len(done), 'lines;', n, 'pairs made;', len(mine), 'of mine')

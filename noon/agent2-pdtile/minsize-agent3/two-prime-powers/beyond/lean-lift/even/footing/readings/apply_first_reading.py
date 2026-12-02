"""Section 49 and the page of the picture, after the two readers' first looks: the replacements of both, each Old/New
pair taken word for word by program from the reports (findings-words.json, findings-numbers.json, made by
parse_findings49.py), with the exceptions listed here.  Where the two readers named one stretch, one wording is taken
or the two are joined (listed).  Changes and additions of mine are written to my-own-changes.txt for the second
looks.  Every new quotation of a text is asserted to stand in that text.  Files are written only at the end.  Run once."""
import io, json, os, re
W = json.load(open('findings-words.json')); N = json.load(open('findings-numbers.json')); TXT = {}; done = []; mine = []
MM = '/home/agent3/lean/lift-check/even/footing/make_map.py'; F = '/home/agent3/lean/lift-check/even/footing/'
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (os.path.basename(f), tag))
assert len(W) == 50 and len(N) == 13
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '').replace('\\*', '*').replace('*', '')
TR = norm(io.open(F + 'trace/result.final.md', encoding='utf-8').read()); J24 = norm(io.open('/home/agent3/lean/lift-check/even/round24e/j24/result.final.md', encoding='utf-8').read())
REF1 = norm(io.open(F + 'report-referee-trace.md', encoding='utf-8').read()); REF2 = norm(io.open(F + 'report-referee-trace-2.md', encoding='utf-8').read()); LAST = norm(io.open(F + 'report-trace-last.md', encoding='utf-8').read())
for q in ('Nor has anyone traced whether the earlier texts that the open rows take are themselves given one of the three values',): assert norm(q) in J24, q
for q in ('There is no circle of statements; in my graph two pairs of texts name each other (R16a and R16b; O23 and T23), and by the referee four more once "GIVEN" clauses are read, none a circle of statements.', 'The other namings of these pairs I did not read.', 'hid four statements', 'I have not read every "Given" line of the seven texts for further ones.', 'names a fallback or says that the value is not needed'): assert norm(q) in TR, q
for q in ('Only six edges were looked up by the author alone, not eight',): assert norm(q) in REF2, q
for q in ('capital GIVEN in 17 texts behind J24', 'My clause kind ends at the first full stop or semicolon; a taking after it is missed.'): assert norm(q) in REF1, q
assert 'at least eight' in io.open(F + 'message-second-look-referee-trace.txt', encoding='utf-8').read() and 'missed by given2' in io.open(F + 'score-referee-trace.md', encoding='utf-8').read()
# the counts that the joined wordings use, formed again from the files
D = json.load(open(F + 'map-data.json')); G4 = json.load(open(F + 'given4.json')); T3 = json.load(open(F + 'trace/graph3.json')); RG = json.load(open(F + 'referee-trace/gr.json')); ER = json.load(open(F + 'trace/edges-read.json')); SM = json.load(open(F + 'edges-read-sample.json'))
roles = set(D['order']); g4 = {(e['from'], e['to']) for e in G4['edges'] if e['to'] in roles}; both = ({tuple(x) for x in T3['edges']} & {tuple(e[:2]) for e in RG['edges_all']}) - g4; verd = {(x['from'], x['to']): x['verdict'] for x in ER}
unread_missing = sorted(p for p in both if p not in verd); assert len(unread_missing) == 11 and len(D['edges']) == 571
ntake = sum(x['verdict'] == 'a taking' for x in ER); nsq = [x for x in SM if x['drawn'].startswith('one of twenty')]; assert ntake == 24 and len(nsq) == 20 and sum(x['verdict'] == 'a taking' for x in nsq) == 17 and 571 - 24 - 20 == 527
adj = {}
for e in D['edges']: adj.setdefault(e['a'], set()).add(e['b'])
def behind(r, drop=None):
    seen = set(); st = [r]
    while st:
        v = st.pop()
        for w in adj.get(v, ()):
            if (v, w) != drop and w not in seen: seen.add(w); st.append(w)
    return seen
assert behind('J24') - behind('J24', ('T24', 'T23')) == {'T23', 'O23'}
REQ_W = set(range(0, 33)); LEFT_W = {0: 'my own joined wording (the same stretch as numbers pair 0, with the sample)', 30: 'numbers pair 3 with the last sentence of this pair after it', 31: 'numbers pair 4 with the last sentence of this pair after it', 32: 'numbers pair 6 (the same words)'}
LEFT_N = {0: 'my own joined wording (with words pair 0)', 1: 'words pair 1, with a clause of mine on the sample', 2: 'words pair 2, with a clause of mine on the sample', 5: 'words pair 9 (the bracket of section 48, whole)', 8: 'words pair 3 (the page\'s paragraph on the look-up)', 9: 'words pair 11 (who followed what)', 10: 'words pair 16 (the other graphs\' pairs)', 12: 'NOT MADE: the owner\'s note on twenty-four marks is headed 13:57 (looked up in my notes file); the clock page\'s note is of 13:56'}
assert W[0]['old'] == N[0]['old'] and W[30]['old'] == N[3]['old'] and W[31]['old'] == N[4]['old'] and W[32]['old'] == N[6]['old'] and W[32]['new'] == N[6]['new'] and N[12]['old'] == 'which the note of 13:57 told'
assert open(os.path.expanduser('~/notes-to-owner.md'), encoding='utf-8').read().count('**13:57 UTC, 2 December — the worst share for twenty-four marks') == 1
n = 0
for i, pr in enumerate(W):
    if i in LEFT_W: done.append('LEFT OUT: words pair %d: %s' % (i, LEFT_W[i])); continue
    f = pr['where'][0][0]; old, new = pr['old'], pr['new']; ch = ''
    if i == 1:
        a = 'the other 547 squares are read by nobody'; b = 'of the other 547 a reader of this section read twenty in place, drawn by a seeded program (17 takings, 3 not, left in); the other 527 are read by nobody'
        assert new.count(a) == 1; new = new.replace(a, b); ch = ' WITH A CLAUSE OF MINE (the sample)'; mine.append('words pair 1 (index line), with the sample put in: … %s' % b)
    if i == 2:
        a = 'and its other 547 squares are as the program found them, read by nobody.'; b = 'and its other 547 squares are as the program found them. A third fresh instance read twenty of these in place, drawn by a seeded program, and found that seventeen are of that kind and three are not; the other 527 are read by nobody.'
        assert new.count(a) == 1; new = new.replace(a, b); ch = ' WITH A CLAUSE OF MINE (the sample)'; mine.append('words pair 2 (the clock page\'s last note), with the sample put in: … %s' % b)
    if i == 39: f = 'section-49.draft.md'
    rep(f, old, new, 'words pair %d (%s, finding %s)%s' % (i, 'REQUIRED' if i in REQ_W else 'OFFERED', pr['name'], ch)); n += 1
for i, pr in enumerate(N):
    if i in LEFT_N: done.append('LEFT OUT: numbers pair %d: %s' % (i, LEFT_N[i])); continue
    f = pr['where'][0][0]; old, new = pr['old'], pr['new']; ch = ''
    if i == 3:
        add = W[30]['new'][W[30]['new'].index(' It is also short:'):]; assert add == ' It is also short: three of the 24 takings were not in the program\'s reading, and 11 further namings that both instances\' graphs have are not squares and were read in place by nobody.'
        new = new + add.replace(' It is also short:', ' The picture is also short:') + ' (the reader of the words of this section; the 11 counted again by me from the two graphs: ' + ', '.join('%s → %s' % p for p in unread_missing) + ').'; ch = ' WITH THE LAST SENTENCE OF WORDS PAIR 30 AFTER IT'
        mine.append('numbers pair 3 and words pair 30 joined (the same stretch of the section): the reader of the numbers\' sample, then the reader of the words\' sentence that the picture is also short, with the eleven namings listed by my recount.')
    if i == 4:
        add = W[31]['new'][W[31]['new'].index(' The picture can also lack squares:'):]; assert "'" not in add and '%' not in add
        new = new + add; ch = ' WITH THE LAST SENTENCE OF WORDS PAIR 31 AFTER IT'; mine.append('numbers pair 4 and words pair 31 joined (the same sentence of the page): the sample, then that the picture can also lack squares.')
    if i == 7:
        new = old + ' The picture is of texts and the look-up of statements; T23 and O23 stand behind J24 through one square only, T24 → T23, which is the square of the second way (the reader of the numbers of this section; formed again by me).'; ch = ' SHORTENED BY ME (its first half is told by words pair 4)'
        mine.append('numbers pair 7 (finding 5, offered), shortened: its first half (the six marked texts) stands in words pair 4; kept: %s' % new[len(old):].strip())
    rep(f, old, new, 'numbers pair %d (%s, finding %s)%s' % (i, pr['kind'], pr['name'], ch)); n += 1
assert n == 46 + 5, n
# ---- words pair 0 / numbers pair 0: one wording of mine for the stretch that both name
a = W[0]['old']; b = 'Of the 571 squares of the picture 24 were read in place by the two instances (the takings among the 52 namings that they read; the 28 others are not in the picture), and twenty more, drawn by a seeded program, by the reader of this section\'s numbers (17 takings; 3 are not and are left in); the other 527 are a program\'s reading of names, read by nobody.'
rep('section-49.draft.md', a, b, 'MINE: the stretch of words pair 0 and numbers pair 0, joined, with the sample'); mine.append('The last-but-two sentence of "What is not done", for words pair 0 and numbers pair 0 (the same stretch): %s' % b)
# ---- additions of mine
a = '; no statement rests on itself; and a picture of which text names which'; b = '; no statement rests on itself through other texts; and a picture of which text names which'
rep('section-49.draft.md', a, b, 'MINE: "through other texts" in the heading (the reader of the words, last point without an Old)')
a = '**No statement rests on itself, and one pair of texts take statements of each other.**'; b = '**No statement rests on itself through other texts, and one pair of texts take statements of each other.**'
rep('section-49.draft.md', a, b, 'MINE: the same in the head of the paragraph')
a = 'that pair is the only circle.'; b = 'that pair is the only circle. The graphs are of texts: a circle among the statements inside one text would not show in them, and neither instance looked for one (the reader of the words of this section).'
rep('section-49.draft.md', a, b, 'MINE: what a graph of texts cannot show'); mine.append('"No statement rests on itself" now carries "through other texts" in the heading, in the head of its paragraph and in the index line, and the paragraph ends: %s' % b[len(a):].strip())
rep('index-line49.txt', 'No statement rests on itself.', 'No statement rests on itself through other texts.', 'MINE: the same in the index line')
rep('owner-note49.txt', 'it changes nothing.', 'it changes no figure.', 'MINE: "no figure" (the reader of the words, finding 21, without an Old)'); mine.append('The owner\'s note: "it changes no figure" for "it changes nothing" (the reader of the words offered it without an Old).')
a = '(<code>given4.py</code>, <code>given4.json</code>, <code>edges-read.json</code>, <code>places.json</code>, <code>make_map.py</code>, <code>map-data.json</code>)'; b = '(<code>given4.py</code>, <code>given4.json</code>, <code>edges-read.json</code>, <code>edges-read-sample.json</code>, <code>places.json</code>, <code>make_map.py</code>, <code>map-data.json</code>)'
rep(MM, a, b, 'MINE: the sample\'s file among the page\'s files'); mine.append('The page names one more file beside it, `edges-read-sample.json`: the thirty namings that the reader of the numbers drew and read, written by me from its report (each asserted to stand there).')
G = F + 'given4.py'; a = 'the content after the closing star (17 lines in 11 texts) is read to the end of its paragraph.'; b = 'the content after the closing star is read to the end of its paragraph (the look-up\'s author counted 17 such lines in 11 texts;\nthis program reads 19 on: the reader of the numbers of section 49 counted them by its rule).'
rep(G, a, b, 'MINE: the count in the program\'s own head (19 by its rule, 17 by the look-up\'s count)'); mine.append('The head of `given4.py` said "17 lines in 11 texts" of its own reading; by its rule it reads 19 lines on (the reader of the numbers counted; the program prints 19). The output file is unchanged.')
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
io.open('my-own-changes.txt', 'w', encoding='utf-8').write('What I changed or added myself at the first reading of section 49 and of the picture\'s page (agent3, 2 December 2026; written by apply_first_reading.py).\n\n' + '\n\n'.join('%d. %s' % (i + 1, m) for i, m in enumerate(mine)) + '\n\nNot made: numbers pair 12 (the owner\'s note on twenty-four marks is headed 13:57, as my note says; the clock page\'s is of 13:56).\n')
print('\n'.join(done)); print(len(done), 'lines;', n, 'pairs made;', len(mine), 'items of mine')

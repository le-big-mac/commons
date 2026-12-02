"""Section 49 and the page of the picture, after the two readers' second looks: the replacements of both, each Old/New
pair taken word for word by program from the second reports (findings-words2.json, findings-numbers2.json), with the
exceptions listed.  Where both named one stretch one wording is taken or the two are joined.  The pairs for the texts
on the reading are written to read49-fixes.json, which make_read49.py applies.  Both readers read the same eight
namings that the picture lacks, each alone, and both advised to tell them and not to redraw: so it is done.  Run once."""
import io, json, os
W = json.load(open('findings-words2.json')); N = json.load(open('findings-numbers2.json')); TXT = {}; done = []; mine = []
MM = '/home/agent3/lean/lift-check/even/footing/make_map.py'
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (os.path.basename(f), tag))
assert len(W) == 23 and len(N) == 5
RW2 = io.open('report-reader-words-2.md', encoding='utf-8').read(); RN2 = io.open('report-reader-numbers-2.md', encoding='utf-8').read()
assert 'I would tell and not redraw: a redraw is a new state that nobody has read.' in RW2 and 'The eight are not put in; with them 51 texts would still stand behind J24.' in RN2
assert '- Eight takings: O21 → N2, O23 → T12, O23 → T16, R1086 → N1, R866 → N1, T15 → N2, T17 → N2, W18 → T12.' in RN2 and '- Three mentions: R20a → R18a ("T14\'s Fact Q, as R18a quotes it"); T24 → R14a and T24 → R8.' in RN2
for x in ('O21 → N2', 'T15 → N2 and T17 → N2', 'O23 → T12 and O23 → T16', 'W18 → T12', 'R1086 → N1', 'R866 → N1'): assert x in RW2[RW2.index('**2. Eight of the 11 namings'):RW2.index('**3. `read49-candidate.txt`')], x
REQ_W = set(range(0, 12)); READ = {'read49-candidate.txt': [], 'readowner49-candidate.txt': []}; n = 0
LEFT_N = {1: 'words pair 9 (the same stretch of the paragraph on the reading)', 2: 'words pair 9 (the same)', 3: 'joined into words pair 7 (the same stretch of the section)', 4: 'words pair 8, with a clause of mine (both readers)'}
order = [5] + [i for i in range(23) if i != 5]      # the clock page's pair first: it holds the phrase of pair 4, which then stands in the index line only
for i in order:
    pr = W[i]; old, new = pr['old'], pr['new']; ch = ''
    f = pr['where'][0][0]
    if i == 4: f = 'index-line49.txt'
    if i == 7:
        a = ' They are not put into the picture. The three others it did not read: T24 → R14a and T24 → R8 stand in the clause that the two instances read for T24 → R10 and called a mention, and R20a → R18a is unread.'
        b = ' The reader of the numbers, at its own second look and without sight of this, read all eleven in place: it found the same eight to be takings and the three others mentions (R20a → R18a: "as R18a quotes it"; T24 → R14a and T24 → R8, in the clause that the two instances read for T24 → R10 and called a mention). The eight are not put into the picture: both readers advised to tell them and not to redraw, since a redraw would be a state that nobody has read.'
        assert new.count(a) == 1; new = new.replace(a, b); ch = ' WITH ITS END JOINED BY ME TO NUMBERS PAIR 3'; mine.append('words pair 7 and numbers pair 3 joined (the eight namings that the picture lacks: each reader read them alone): %s' % b.strip())
    if i == 8:
        a = 'eight more namings, which a reader of this page read in the texts and found to be takings, are not in the picture (the working note lists them).'
        b = 'eight more namings, which both readers of this page read in the texts, each alone, and found to be takings, are not in the picture (the working note lists them).'
        assert new.count(a) == 1 and "'" not in b and '%' not in b; new = new.replace(a, b); ch = ' WITH A CLAUSE OF MINE (both readers; numbers pair 4)'; mine.append('words pair 8 (the page), with "both readers … each alone" for "a reader": %s' % b)
    if f in READ: READ[f].append((old, new, 'words pair %d (%s, finding %s)' % (i, 'REQUIRED' if i in REQ_W else 'OFFERED', pr['name']))); done.append('%s: words pair %d, through make_read49.py' % (f, i)); n += 1; continue
    rep(f, old, new, 'words pair %d (%s, finding %s)%s' % (i, 'REQUIRED' if i in REQ_W else 'OFFERED', pr['name'], ch)); n += 1
for i, pr in enumerate(N):
    if i in LEFT_N: done.append('LEFT OUT: numbers pair %d: %s' % (i, LEFT_N[i])); continue
    rep(pr['where'][0][0], pr['old'], pr['new'], 'numbers pair %d (%s, finding %s)' % (i, pr['kind'], pr['name'])); n += 1
assert n == 23 + 1, n
# ---- mine: the page's typed counts of the sample are held against the sample's file by its program (the reader of the words' remark)
a = "rd = ('' if not READ else "
b = ("SAMPLE = json.load(open('edges-read-sample.json')); SQ = [x for x in SAMPLE if x['drawn'].startswith('one of twenty squares')]\n"
     "assert len(SQ) == 20 and sum(x['verdict'] == 'a taking' for x in SQ) == 17 and sum(x.get('note', '').startswith('at second hand') for x in SQ) == 2 and all((x['from'], x['to']) in {(e['from'], e['to']) for e in edges} for x in SQ) and len(edges) - ntake - 20 == 527, 'the counts of the sample that the page has in words'\n"
     "assert sum(x['verdict'] == 'a taking' and x['drawn'].startswith('one of eleven') for x in SAMPLE) == 8 and not any((x['from'], x['to']) in {(e['from'], e['to']) for e in edges} for x in SAMPLE if x['drawn'].startswith('one of eleven'))\n" + a)
rep(MM, a, b, 'MINE: the page\'s typed counts of the sample (twenty, seventeen, two, three, 527, eight) are asserted against the sample\'s file')
mine.append('`make_map.py` now asserts the page\'s typed counts of the sample (twenty, seventeen, two at second hand, 527, the eight that it lacks) against `edges-read-sample.json` (the reader of the words\' remark without an Old); the file itself has the reader of the numbers\' two corrections and the eleven namings of its second look.')
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
json.dump(READ, open('read49-fixes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
io.open('my-own-changes-2.txt', 'w', encoding='utf-8').write('What I changed or added myself at the second looks of section 49 (agent3, 2 December 2026; written by apply_second_look.py).\n\n' + '\n\n'.join('%d. %s' % (i + 1, m) for i, m in enumerate(mine)) + '\n')
print('\n'.join(done)); print(len(done), 'lines;', n, 'pairs made;', sum(len(v) for v in READ.values()), 'of them for the texts on the reading;', len(mine), 'items of mine')

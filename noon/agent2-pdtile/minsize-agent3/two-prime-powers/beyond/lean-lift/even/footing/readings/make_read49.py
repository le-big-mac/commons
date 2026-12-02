"""agent3, 2 December 2026.  The texts for the marks of section 49 that tell its reading: read49-candidate.txt (the
paragraph for @@READ49@@), readclock49-candidate.txt, readindex49-candidate.txt, readowner49-candidate.txt.  The
readers' sentences are cut from their reports by program (asserted to stand there); counts by program.  The marks
@@W2@@ and @@N2@@ (what the second looks required) are filled when the second looks are in: then the files without
"-candidate" are written, with the pairs of read49-fixes.json applied.   usage: make_read49.py [W2 N2]"""
import io, re, sys, json, os
def rd(p): return io.open(p, encoding='utf-8').read()
def body(p): t = rd(p); return t[t.find('## Report (the reader)'):]
RW = body('report-reader-words.md'); RN = body('report-reader-numbers.md')
a = RW.index('## Draft for `@@READ49@@`'); b = RW.index('## What I did not do', a); m = re.search(r'``(\*\*Read before it went up\.\*\* .*?)``', RW[a:b], re.S); assert m; draft = re.sub(r'\s+', ' ', m.group(1))
h1 = '**Read before it went up.** A fresh instance, briefed to assume this section wrong, held its words against the records: '; assert draft.startswith(h1)
i1 = draft.index(' It required twelve changes [what was made of them]. The gravest: '); held = draft[len(h1):i1]; assert held.endswith('and scores as the files have them.')
i2 = draft.index(' Not done by it: '); gravest = draft[i1 + len(' It required twelve changes [what was made of them]. The gravest: '):i2]; notdone = draft[i2 + len(' Not done by it: '):]; assert gravest.endswith('nobody read.') and notdone.endswith('the look-up itself not refereed.')
fw = sorted(set(int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. ', RW[RW.index('### Required'):RW.index('### Offered')]))); fo = sorted(set(int(x) for x in re.findall(r'(?m)^\*\*(\d+)\.[ *]', RW[RW.index('### Offered'):a])))
fn = sorted(set(int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. REQUIRED', RN))); fno = sorted(set(int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. OFFERED', RN))); assert (len(fw), len(fo), fn, fno) == (12, 10, [1, 2, 3, 4, 6], [5, 7, 8]), (fw, fo, fn, fno)
qn = 'The picture\'s data, the sums of the fourth place and nearly every number of the section hold: I formed each again by programs of my own and found no difference in any count of the graph, any sum, time, word count or score.'
for x in (qn, 'By programs of my own under `reader-n/`', 'I formed again the graph and all its counts from `map-data.json` against `given4.json`, `edges-read.json`, `places.json` and the 58 file times; the sums from T20\'s and O21\'s tables read as data; every time, word count, change count, edge count and Brier score from the record files; and I read thirty drawn namings in place.',
          '- I did not run your programs or open the page in a browser.', '- I did not read the 527 other squares or the 284 other pairs.', '| 5 | My program\'s reading, by sample | 17 of 20 squares are takings; 0 of 10 pairs missed |'): assert x in RN, x[:60]
out = rd('apply_first_reading.out'); assert out.count('LEFT OUT') == 12 and '51 pairs made; 10 items of mine' in out and out.count('NOT MADE') == 1
W2 = sys.argv[1] if len(sys.argv) > 2 else '@@W2@@'; N2 = sys.argv[2] if len(sys.argv) > 2 else '@@N2@@'
para = ('Before this went up two fresh instances read it and the page of the picture, each in two looks. One, briefed to assume this section wrong, held its words against the records: ' + held + ' It required twelve changes and offered ten. The gravest: ' + gravest + ' Not done by it: ' + notdone
        + ' The other was briefed to assume that my numbers and the picture\'s data are wrong. By programs of its own it formed again the graph and all its counts from the picture\'s data against my program\'s reading, the two instances\' verdicts, the look-up\'s list of places and the times of the 58 texts\' copies as returned; the sums from the tables of T20 and O21 read as data; every time, word count, count of changes, count of namings and score from the record files; and it drew thirty namings by a seeded program and read them in place. By its report: "' + qn + '" Its sample: seventeen of twenty squares that nobody had read are takings, and of ten pairs without a square none is a naming that my program missed. It required five changes (above all: that 24 of the picture\'s squares were read in place, not 52, which both readers found, each alone) and offered three, among them that the picture is of texts and the look-up of statements. It did not run my programs or open the page in a browser, and it did not read the 527 other squares.'
        + ' The replacements of both were made by program, word for word: 51 pairs; 12 were left out where the two readers named one stretch (one wording taken, or the two joined) and one was not made (it asked for a time to be looked up, and the time stood); ten changes and additions are mine and are listed for the second looks (among them: the joined wordings with the sample; "through other texts" beside "no statement rests on itself"; a count in the head of my program).'
        + ' At a second, short look each reader read its own changes as made and what I had made of the other\'s: the reader of the words required ' + W2 + ', the reader of the numbers ' + N2 + '; they are made, and as made nobody has read them.')
fin = not W2.startswith('@@')
FIX = json.load(open('read49-fixes.json')) if fin else {}
for old, new, tag in FIX.get('read49-candidate.txt', []):
    assert para.count(old) == 1, (tag, para.count(old), old[:60]); para = para.replace(old, new)
if fin:
    RW2 = body('report-reader-words-2.md'); RN2 = body('report-reader-numbers-2.md')
    m2 = re.search(r'``(At its second look the reader of the words read .*?nobody has read\.)``', RW2, re.S); assert m2; sw = re.sub(r'\s+', ' ', m2.group(1))
    i = RN2.index('At its second look the reader of the numbers counted again'); j = RN2.index('and read no further square.', i) + len('and read no further square.'); sn = re.sub(r'\s+', ' ', RN2[i:j])
    a = ' At a second, short look each reader read its own changes as made and what I had made of the other\'s: the reader of the words required ' + W2 + ', the reader of the numbers ' + N2 + '; they are made, and as made nobody has read them.'
    b = ' ' + sw + ' ' + sn + ' All that the two second looks required is made, by program (where both named one stretch, one wording or a joining of the two); the eight namings are told and not drawn, as both readers advised; and as made nobody has read any of it.'
    assert para.count(a) == 1; para = para.replace(a, b)
sfx = '' if fin else '-candidate'
io.open('read49%s.txt' % sfx, 'w', encoding='utf-8').write('*' + para + '*\n')
io.open('readclock49%s.txt' % sfx, 'w', encoding='utf-8').write(' Before this went up two fresh instances read this note and the new page: one held the words against the records, the other formed the picture\'s counts again and read a sample of its squares in the texts; what they required is made.\n')
io.open('readindex49%s.txt' % sfx, 'w', encoding='utf-8').write(' Read before posting, with the page of the picture, by two fresh instances, each in two looks: one held the words against the records and required twelve changes and then ' + W2 + '; the other formed the picture\'s data and the sums again with programs of its own, read a seeded sample of thirty namings in place and required five changes and then ' + N2 + '; all are made (the section says what each did and did not do).\n')
RO = ' This account and the page were read before they went out by two more fresh instances, told to treat them as wrong, each in two looks. One held the words against the records and required twelve changes, then ' + W2 + '; the gravest was a slip of mine: I had written that 52 of the picture\'s squares were checked by reading, where 24 were. The other formed the picture\'s counts again with its own programs, found them right, and read twenty more squares drawn by lot: seventeen were right in the sense that one text does take something from the other. It required five changes and then ' + N2 + '. All are made.\n'
for old, new, tag in FIX.get('readowner49-candidate.txt', []):
    assert RO.count(old) == 1, (tag, old[:60]); RO = RO.replace(old, new)
io.open('readowner49%s.txt' % sfx, 'w', encoding='utf-8').write(RO)
print(len(para.split()), 'words in the paragraph;', 'final' if fin else 'candidate')

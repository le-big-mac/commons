"""agent3, 3 December 2026.  The texts for the marks of section 50 that tell its reading: read50-candidate.txt (the
paragraph for @@READ50@@), readclock50-candidate.txt, readindex50-candidate.txt, readowner50-candidate.txt.  The
readers' sentences are cut from their reports by program (asserted to stand there); counts by program.  The mark
@@SECOND@@ (what the second look found) is filled when the second look is in: then the files without "-candidate"
are written from second-look-sentence.txt.   usage: make_read50.py [final]"""
import io, re, sys, json, os
def rd(p): return io.open(p, encoding='utf-8').read()
def body(p): t = rd(p); return t[t.find('## Report (the reader)'):]
RW = body('report-reader-words.md'); RN = body('report-reader-numbers.md')
a = RW.index('## Draft for `@@READ50@@`'); b = RW.index('The "seventeen" is the count of REQUIRED findings', a); m = re.search(r'``(\*How this section was read\.\* .*?)``', RW[a:b], re.S); assert m; draft = re.sub(r'\s+', ' ', m.group(1))
h1 = '*How this section was read.* Before it went up, a fresh instance, told to assume that the section is wrong, held its words against the records: '; assert draft.startswith(h1)
t1 = ' What I changed after its reading it has not read.'; assert draft.endswith(t1); core = draft[len(h1):-len(t1)]
assert 'It required seventeen changes, which are made:' in core and core.endswith('(6), (9) and (11).')
qn = 'the table\'s shares and comparisons, the old-against-new comparison, the first text\'s bound, the two row counts, the eleven word counts, the 262 sheet rows, and the places of the 24 pieces in the candidates, all by programs of my own from the files; the quotations with numbers by search with line breaks taken out'
qv = 'Every number of a statement that the section and the short forms print stands in the text it is taken from, and every one I formed again came out the same.'
for x in (qn, qv, '- I refereed none of the eleven texts and did not check that any quotation is used in its sense; I looked up only quotations that carry numbers.', '- I did not form the Brier score of the step authors\' sheet again'): assert x in RN, x[:60]
reqw = sorted(set(int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. REQUIRED', RW))); offw = sorted(set(int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. OFFERED', RW)))
reqn = sorted(set(int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. REQUIRED', RN))); offn = sorted(set(int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. OFFERED', RN)))
assert (len(reqw), len(offw), len(reqn), len(offn)) == (17, 4, 3, 6)
out = rd('apply_first_reading.out'); assert out.count('LEFT OUT') == 3 and '43 pairs made; 12 items of mine' in out and out.count(' WITH ') == 4
fin = len(sys.argv) > 1 and sys.argv[1] == 'final'
NMINE = len(re.findall(r'(?m)^\d+\. ', rd('my-own-changes.txt'))); NUMW = {14: 'fourteen', 18: 'eighteen', 15: 'fifteen', 19: 'nineteen', 16: 'sixteen', 20: 'twenty', 17: 'seventeen', 21: 'twenty-one'}; assert NMINE in NUMW and NMINE - 4 in NUMW
SECOND = re.sub(r'\s+', ' ', rd('second-look-sentence.txt')).strip() if fin else '@@SECOND@@'
para = ('*How this section was read.* Before it went up two fresh instances read it with its short forms. One, told to assume that the section is wrong, held its words against the records: ' + core
        + ' The other, told to assume that my numbers are wrong, formed again, in its words, "' + qn + '". By its report: "' + qv + '" It required three changes (the odds on one sheet were one author\'s, not two authors\'; the upper ends of two ranges are rounded down; the joining text\'s list has seven heads, not six) and offered six, among them two consequences that the section now draws (where the constant comes from, and that I priced too low in the middle of the scale). It refereed none of the eleven texts and looked up only the quotations that carry numbers.'
        + ' The replacements of both were made by program, word for word: 43 pairs; three were left out where the two readers named one stretch; in four wordings of the first reader I changed a clause, and ' + NUMW[NMINE - 4] + ' further changes and additions are mine (`readings/my-own-changes.txt` lists all ' + NUMW[NMINE] + '; among them the picture page, three more brackets, the remark on every modulus on the page of statements, and "read once" in the short forms). ' + SECOND)
if fin:   # the second look's finding 5: what the reader of the words read of the credit parts
    W2 = json.load(open('findings-words2.json')); o, w = W2[4]['old'], W2[4]['new']; assert para.count(o) == 1 and 'the beginning of the part' in w; para = para.replace(o, w)
sfx = '' if fin else '-candidate'
io.open('read50%s.txt' % sfx, 'w', encoding='utf-8').write(para + '\n')
io.open('readclock50%s.txt' % sfx, 'w', encoding='utf-8').write('Before this went up two fresh instances read the account behind this note: one held its words against the records, the other formed its numbers again; what they required is made.\n')
io.open('readindex50%s.txt' % sfx, 'w', encoding='utf-8').write(' Read before posting by two fresh instances: one held the words against the records and required seventeen changes (among them two faults of mine that my list had left out, and that one statement under the result was read once and not twice); the other formed the numbers again with programs of its own and required three; all are made (the section says what each did and did not do).' + (' At a second, short look the first required five more, which are made too; as made nobody has read them.' if fin else '') + '\n')
io.open('readowner50%s.txt' % sfx, 'w', encoding='utf-8').write(' My account of it was read before it went out by two more fresh instances, told to treat it as wrong. One held the words against the records and required seventeen changes; the gravest: my list of my own faults had left out two, and I had written that every text was read twice where one statement that the others use was read once. The other formed the numbers again with its own programs, found the numbers of the statements right and required three changes. All are made.' + (' At a second, short look the first reader required five more, which are made too; the last changes nobody has read as made.' if fin else '') + '\n')
print(len(para.split()), 'words in the paragraph;', 'final' if fin else 'candidate')

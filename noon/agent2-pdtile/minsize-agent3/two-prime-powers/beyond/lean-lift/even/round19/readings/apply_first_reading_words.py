"""Section 34, after the first report of the reader of the words (report-reader-words.md): its required findings 1 to
19 and its offered findings 20 to 24 and 29, each as the report gives Old -> New (taken from findings-words.json,
which parse_findings.py made from the report), except where a note below says that I worded it otherwise.
Run once, in the round's folder, AFTER the reader of the numbers is back too; then make_pieces.py and build_sec34.py.
usage: apply_first_reading_words.py"""
import io, json, os
H = os.path.expanduser
P = json.load(open('findings-words.json', encoding='utf-8'))
FILES = {'make_page.py': H('~/signspicture/v6/make_page.py')}
done = []
def rep_in(path, a, b, tag):
    s = io.open(path, encoding='utf-8').read()
    assert s.count(a) == 1, (tag, s.count(a), a[:70])
    io.open(path, 'w', encoding='utf-8').write(s.replace(a, b)); done.append(tag)
# ---- the pairs taken word for word
SKIP = {9: 'finding 7: worded by me below (the list is given reduced modulo 9699690)',
        24: 'finding 17 (b): the report gives two endings; made below with the ending for (a) taken',
        33: 'finding 19: made below (the program is held back with the eighteen-element files)',
        6: 'finding 6, first sentence: the reader of the numbers has the same sentence (its finding 2); merged in apply_first_reading_numbers.py',
        7: 'finding 6, second sentence: merged likewise',
        8: 'finding 6, third sentence: the wording of the reader of the numbers (its finding 3) is taken, in apply_first_reading_numbers.py',
        17: 'finding 10 (b): merged with the offered wording of the reader of the numbers, in apply_first_reading_numbers.py'}
for k, p in enumerate(P):
    if k in SKIP: continue
    assert len(p['where']) == 1 and p['where'][0][1] == 1, (k, p['where'])
    f = p['where'][0][0]; rep_in(FILES.get(f, f), p['old'], p['new'], 'pair %d (finding %s) in %s' % (k, p['finding'], f))
# ---- finding 7: the lift's list, given as it is modulo 9699690
B4 = [62700, 367080, 734160, 1101240, 1468320, 1835400, 2202480, 2569560, 2662660, 3611520, 4108104, 5325320, 6075060, 8729721, 11536800, 12609597, 14022000, 16035240, 16489473]
B2 = sorted(b % 9699690 for b in B4)
old = "A lift with 131008 exists: " + str(B4) + " on Z_9699690 (`mine/lift19_44.py`, counted by"
new = ("A lift with 131008 exists: " + str(B2) + " on Z_9699690 (`mine/lift19_44.py`; its output prints the multiset by representatives modulo 19399380, " + str(B4)
       + ", on which modulus it has 131008 too; counted by")
rep_in('section-34.draft.md', old, new, 'finding 7 (my wording: the list reduced modulo 9699690, by this program)')
# ---- finding 17 (a): a bracket in section 17, and (b) with the ending for (a)
io.open('sec17-nineteen.txt', 'w', encoding='utf-8').write(" [Added @@NOW@@ UTC, 30 November: by section 34, given section 17's third text and texts of sections 30 to 33, β(19) = 32763/262144, and the least share of good signings on every Z_n for nineteen elements is exactly 98309/131072, attained on Z_19399380 and, by a computation of mine from the nineteen-element text's list, on no modulus that is twice an odd number. For eighteen elements the value is not known.]\n")
rep_in('build_sec34.py', "s = after(s, \"given section 17's third text and texts of this section and of sections 31 and 32: section 33. For m = 19 nothing says so.]\", 'sec30-nineteen.txt')",
       "s = after(s, \"by a computation of mine from the seventeen-element text's lists, on no modulus that is twice an odd number.]\", 'sec17-nineteen.txt')\n"
       "s = after(s, \"given section 17's third text and texts of this section and of sections 31 and 32: section 33. For m = 19 nothing says so.]\", 'sec30-nineteen.txt')", 'finding 17 (a): the bracket in section 17')
p = P[24]
rep_in('section-34.draft.md', p['old'], p['new'] + ", and in section 17 after the brackets on its table's bounds.", 'finding 17 (b)')
# ---- finding 19: the program that makes the referees' briefs is held back with the eighteen-element files
rep_in('front-row.txt', "all made by `round19/mine/make_referee_briefs_19.py`, their reports", "all made by a program of mine that comes with the eighteen-element role's files, whose referees' briefs it also makes, their reports", 'finding 19 (held back)')
print(len(done), 'replacements made:'); [print('  ', d) for d in done]
print('skipped pairs, made otherwise:', SKIP)

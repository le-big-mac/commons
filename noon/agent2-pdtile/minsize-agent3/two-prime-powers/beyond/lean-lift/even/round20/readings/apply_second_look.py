"""Section 36, after the second looks of the two readers: their replacements (taken by program from the parsed reports,
findings-words-2.json and findings-numbers-2.json: W<i>, N<i>), and four small changes of my own that nobody has read as
made.  Run once; then make_pieces36.py and build_sec36.py.  usage: apply_second_look.py"""
import io, json
WJ = json.load(open('findings-words-2.json')); NJ = json.load(open('findings-numbers-2.json'))
TXT = {}; done = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
def take(f, src, i, new=None):
    pr = (WJ if src == 'W' else NJ)[i]
    rep(f, pr['old'], pr['new'] if new is None else new, '%s%d%s' % (src, i, '' if new is None else ', made otherwise'))
P = 'make_pieces36.py'; D = 'section-36.draft.md'
# ---- the words reader's second look (its replacements 1 to 23; W0..W22 are 1 to 21 in order, 7 and 17 having two pairs)
for i in (0, 1, 5, 6, 7, 8, 9, 10, 13): take(P, 'W', i)
for i in (2, 4, 11, 12): take(D, 'W', i)
take('owner-note36.txt', 'W', 3); take('owner-note36.txt', 'W', 19); take('owner-note36.txt', 'W', 22)
take('read36.draft.txt', 'W', 14); take('readsigns36.draft.txt', 'W', 15); take('readindex36.draft.txt', 'W', 16); take('readowner36.draft.txt', 'W', 17)
for f in ('index-line36.txt', 'signs-status36.txt'): take(f, 'W', 21)
# its replacement 22: section 35's sentence on the accounting gets a dated bracket (a new piece; the builder places it)
io.open('sec35-accounting20.txt', 'w', encoding='utf-8').write(" [Added @@NOW@@ UTC, 30 November: run since, with the exact values up to twenty put in (section 36): nothing below the ceilings that the picture shows for twenty-one to twenty-six elements.]\n")
a = "s = after(s, \"a first step would be a table like T18's, whose last column needs twenty elements at divisors prime to 3.\", 'sec35-twenty.txt')\n"
rep('build_sec36.py', a, a + "s = after(s, \"was not run again with the values for eighteen and nineteen put in.\", 'sec35-accounting20.txt')\n", 'W23 (its replacement 22)')
# its replacement 23, which my parser did not read
rep(D, "every placement of the record's ten pairs modulo 7, by a test modulo two primes", "every placement of the ten pairs of the box's multiset modulo 7, by a test modulo two primes", "the words reader's replacement 23")
# ---- the numbers reader's second look
take(D, 'N', 0); take('read36.draft.txt', 'N', 1); take(P, 'N', 4)
# one place, two readers (N2 and W20): the words reader's form, with "counts" since there are two now
rep('read36.draft.txt', "It gave the reason why one element lifts the record, which stands", "It gave a reason why one element lifts the record, held by counts over the 210 and no proof, which stands", 'N2 and W20, one place')
# one place, two readers (N3, required, and the second pair of W17, W18): the numbers reader's words, whose reason it is
take('readowner36.draft.txt', 'N', 3)
# ---- four small changes of my own, read by nobody as made
rep(D, "and one theorem of each of four other texts one of the four others", "and one statement of each of four other texts one of the four others", 'mine: "statement" (one of the four is a corollary; the words reader\'s nit)')
rep(P, "in some with a count of the author's or a later state of things added", "in some with a count of the author's or a later state of things added, in one in the author's notation", 'mine: one flagged place is made in the author\'s notation (the words reader could not sort it)')
rep(P, "The table text's search was short (\" + Q('T20', \"five runs of fourteen minutes, 3 to 7 starts each\") + \").", "The table text's search was short (\" + Q('T20', \"five runs of fourteen minutes, 3 to 7 starts each\") + \"), and of what it is given its author says: \" + Q('T20', \"N1, T12, T13, T14 were not opened\") + \".", 'mine: one more line of the words reader\'s list')
rep(D, "the picture's marking for twenty-four had 3203380)", "the picture's marking for twenty-four, which was the marking for twenty-two with two more marks on one hour and came from no search, had 3203380)", 'mine: the last line of the words reader\'s list')
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
print(len(done), 'replacements made:'); [print('  ', d) for d in done]

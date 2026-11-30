"""Section 37, after the second looks of the two readers: their replacements in the sources and in the drafts of the
paragraphs on the readings, taken by program from the two second reports (W<i>: an index of findings-words-2.json; the
numbers reader's from its report's own forms), then the paragraphs on the readings written out with their sentences on
the second looks (read37.txt, readclock37.txt, readsigns37.txt, readindex37.txt, readowner37.txt).  One slip of mine is
added to slips.txt (mine, read by nobody).  Run once.  usage: apply_second_look.py"""
import io, json, re
WJ = json.load(open('findings-words-2.json'))
t = io.open('report-reader-numbers-2.md', encoding='utf-8').read(); t = t[t.index('## Report'):]
NB = re.findall(r'Old:\s*\n```\n(.*?)\n```\s*\nNew:\s*\n```\n(.*?)\n```', t, re.S); assert len(NB) == 2
NL = re.findall(r'Old: `([^`]+)`\s*→\s*New: `([^`]+)`', t); assert len(NL) == 4
N3 = re.findall(r'- Old: `([^`]+)`\s*\n- New: `([^`]+)`', t); assert len(N3) == 1
TXT = {}; done = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
def takew(i):
    pr = WJ[i]; assert len(pr['where']) == 1 and pr['where'][0][1] == 1, pr['where']; rep(pr['where'][0][0], pr['old'], pr['new'], 'the words reader, %s (pair %d)' % (pr['tag'], i))
# the words reader: S1 to S6 required, S7 to S14 offered; all taken as given (S7 is also the numbers reader's offered 4)
for i in range(len(WJ)): takew(i)
assert NL[0][0] + ':' == WJ[8]['old'] and NL[0][1] + ':' == WJ[8]['new'], NL[0]
# the numbers reader: 1 and 2 required (the argument for 496916 with what it needs), 3 required (its own seventeen multisets), 5, 6, 7 offered
rep('section-37.draft.md', NB[0][0], NB[0][1], 'the numbers reader, 1 (required)')
rep('make_pieces37.py', NB[1][0], NB[1][1], 'the numbers reader, 2 (required)')
rep('read37.draft.txt', N3[0][0], N3[0][1], 'the numbers reader, 3 (required)')
rep('readowner37.draft.txt', NL[1][0], NL[1][1], 'the numbers reader, 5 (offered)')
rep('read37.draft.txt', NL[2][0], NL[2][1], 'the numbers reader, 6 (offered)')
rep('read37.draft.txt', NL[3][0], NL[3][1], 'the numbers reader, 7 (offered)')
# mine: the gravest finding of the reading among my own slips
rep('slips.txt', "And a file of mine recorded", "And in this account itself, until its reader of the words said so, I called mine, in ten places, the line that puts K21 and O21 together, which my brief plans and each of the three texts states. A file of mine recorded", 'mine: the slip of this account')
for f, s in TXT.items(): io.open(f, 'w', encoding='utf-8').write(s)
# ---- the paragraphs on the readings, written out
SEC = ("At their second looks, short ones, neither found a point that fails. The reader of the words, without its copies, found each of its twenty-six required findings made, as it had asked or otherwise and then rightly (the other reader's counts had overtaken some of its words), and read as new what had come in since: the lift with 496908 and the upper end 496916, the sentence of \"Given\" on the even moduli, the new items under \"What a reader should also know\", the new sentences of the short forms and this paragraph. It required six more changes: a credit to the other reader for the lift and the upper end under \"Whose it is\"; the computed table in the page of statements' sentence on the second text; the fourteen seconds in the note to the owner; a clause of its own first wording on section 35; a fourth referee's word on a small breach; and \"none in a number\" in the paragraphs on the readings, which holds only of the numbers of the result. It did not read again what had not changed, read the candidate pages and the picture only by searching for the changed stretches, and did not referee the other reader's argument for 496916. "
       "The reader of the numbers found its three required changes and its offered ones made, as asked or otherwise without loss; held my count for the 29 types against its own by command (equal type by type, 52 the least); found its multiset told rightly; counted seven more multisets with 248460 from the definition, whose best lifts stay within the bounds told; and required three replacements: the argument for 496916 with everything that it needs named, here and under \"Given\", and its own seventeen multisets told as they were (seven, seven and three). It corrected its first report in one point: it had let \"mine\" stand for the joining line after a search of two phrases. All these replacements are made, by a script, with one sentence of my own among my slips; nobody has read them as made.")
SHORT = "At second, short looks both found their changes made; the reader of the words required six more changes and the reader of the numbers three replacements of wording, none in a number of the result; they are made, and nobody has read them as made."
def out(draft, final, second):
    s = io.open(draft, encoding='utf-8').read().strip()
    if '@@SECOND@@' in s: assert s.count('@@SECOND@@') == 1; s = s.replace('@@SECOND@@', second)
    assert '@@' not in s, draft; io.open(final, 'w', encoding='utf-8').write(s + '\n')
out('read37.draft.txt', 'read37.txt', SEC); out('readindex37.draft.txt', 'readindex37.txt', SHORT); out('readowner37.draft.txt', 'readowner37.txt', SHORT)
out('readclock37.draft.txt', 'readclock37.txt', ''); out('readsigns37.draft.txt', 'readsigns37.txt', '')
print(len(done), 'replacements made; five paragraphs on the readings written'); open('apply_second_look.out', 'w').write('\n'.join(done) + '\n')

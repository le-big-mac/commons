"""Section 36, after the first reports of the two readers: the replacements in section-36.draft.md, in the short pieces
(.txt) and in build_sec36.py.  The readers' Old and New are taken by program from the parsed reports (W<i>: an index of
findings-words.json; N<i>: of findings-numbers.json); where two findings name one stretch, or where I made a finding
otherwise, it is said at its place.  My own held changes (my-own-changes-held.txt) are made here too.
Run once, before apply_first_reading_pieces.py's make_pieces36.py and build_sec36.py.  usage: apply_first_reading_draft.py"""
import io, json
WJ = json.load(open('findings-words.json')); NJ = json.load(open('findings-numbers.json'))
TXT = {}; done = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
def take(f, src, i, new=None, old=None):
    pr = (WJ if src == 'W' else NJ)[i]
    rep(f, pr['old'] if old is None else old, pr['new'] if new is None else new, '%s%d (finding %s)%s' % (src, i, pr['finding'], '' if new is None else ', made otherwise'))
D = 'section-36.draft.md'
# ---- the words reader, as given
for i in (0, 1, 2, 19, 22, 23, 47, 52, 54, 55, 56, 57, 58, 64, 65, 67, 69, 70, 71, 72): take(D, 'W', i)
# W25 (finding 14) and the numbers reader's finding 5 name one stretch: the words reader's New, with the other's "only"
take(D, 'W', 25, new="free on Z_2835, Z_8505 and Z_14175, and on Z_2835 only with each of the thirteen first splits that ten pairs can have held (and once with all ten pairs in one class modulo 3)")
# W26 (finding 16), with the sentence that its finding 15 asks to add
take(D, 'W', 26, new=WJ[26]['new'] + " Section 33's sentence on the picture's row for twenty-four marks and section 34's \"Twenty elements and beyond\" have one each.")
# ---- the numbers reader: N2 (3150 are partitions), N5 (which multiset is lifted; it covers the words reader's W68),
# N11 (the line itself in the opening paragraph), N12 (the two classes of two)
for i in (2, 5, 11, 12): take(D, 'N', i)
# N6 (why one element is enough; the reader's own), with the words reader's W53 made inside it and with my second count
new = NJ[6]['new']
a = "where at eighteen only two of twelve multisets could be lifted at all,"; assert new.count(a) == 1
new = new.replace(a, "where at eighteen only two of twelve multisets had a pattern with overlap 0,")
a = "it is that reader's, and no one else has read it."; assert new.count(a) == 1
new = new.replace(a, "it is that reader's; I have since counted the same list of labels and totals over the 210 with my own program for the bad signings (`lean-lift/even/twenty-even/why20.py`), and no one else has read it.")
a = "The list of labels and totals is a count over the 210, not a proof on paper."; assert new.count(a) == 1
new = new.replace(a, "The list of labels and totals is a count over the 210, made twice, not a proof on paper.")
take(D, 'N', 6, new=new)
take(D, 'N', 7)
# numbers 4, 8 and 9 are made in the words reader's stretches W52, W55 and W2 (the same places, the same sense)
# ---- words 49, without replacements there: (c) and (d)
rep(D, "20 where the text had 22 in a side statement", "20 where the text had 22 in a numbered fact (its Fact E20 (ii))", 'words 49 (c)')
rep(D, "and that the value of section 35 is not needed for the table (the third and the second)", "and that the value of section 35 is not needed for the table, with what the two new lemmas would give for two rows of the eighteen-element text's table (8594 and 8860 where it has 8722 and 8956; both rows were closed there) (the third and the second)", 'words 49 (d)')
# ---- my own held change 1: the third text's accounting was run again while the readers read
rep(D, "The accounting of section 17's third text was not run again with the values for eighteen to twenty put in.", "The accounting of section 17's third text, run again with the exact values up to twenty put in (`lean-lift/even/twenty/third_text_bookkeeping_up_to_20.py`), gives nothing below the ceilings that the picture shows for twenty-one to twenty-six elements; for twenty-one it gives the number that it gave before.", 'my own held change 1')
# ---- the short pieces
take('signs-whose36.txt', 'W', 10); take('signs-whose36.txt', 'W', 76); take('signs-whose36.txt', 'W', 77)
for i in (15, 24, 33, 38, 78, 79, 80): take('owner-note36.txt', 'W', i)
rep('owner-note36.txt', "- **My own errors of this round:**", "- **Nothing in this costs money, and nothing needs a decision from you.**\n- **My own errors of this round:**", "words 48: a line on cost and decisions")
take('front-row36.txt', 'W', 27); take('files-entry36.txt', 'W', 28)
take('signs-three36.txt', 'W', 29); take('index-line36.txt', 'W', 30); take('index-line36.txt', 'W', 86)
take('clock-last36.txt', 'W', 32); take('front-head36.txt', 'W', 34)
take('clock-twice36.txt', 'N', 10)          # the words reader's finding 22, first form: the recount agreed
for f in ('index-line36.txt', 'signs-status36.txt'):
    take(f, 'W', 37); take(f, 'N', 13)
take('sec33-twenty-a.txt', 'W', 81)
for i in (82, 83, 84): take('signs-status36.txt', 'W', i)
take('signs-print36.txt', 'W', 85); take('sec30-dots20.txt', 'W', 89)
rep('front-row36.txt', "`even_lift20-lift-a.out`, `expect-even20.md`", "`even_lift20-lift-a.out`, `even_lift20_named.py` with `even_lift20-named.out`, `why20.py` with `why20.out`, `expect-even20.md`", 'W87 (finding 48), with my second count of the reason')
rep('front-row36.txt', "made by the programs in `round20/mine/`", "most of them made by the programs in `round20/mine/`", 'W88 (finding 48)')
rep('front-row36.txt', "`twenty/recount20.py` with their outputs", "`twenty/recount20.py`, `twenty/third_text_bookkeeping_up_to_20.py` with their outputs", 'my own held change 2')
# the records of my check of the last replacements, named in the row
rep('front-row36.txt', "with my messages (`message-*.txt`,", "my check of the last replacements (`round20/mine/check_last2.py`, `flagged_last.py`, with the outputs `check-last2-*.out` and `flagged-last-*.out`), with my messages (`message-*.txt`,", 'the records of my check of the last replacements (words 6)')
# ---- words 15: two stale sentences of sections 33 and 34 get a dated bracket each (new pieces; build_sec36.py places them)
io.open('sec33-row24.txt', 'w', encoding='utf-8').write(" [Added @@NOW@@ UTC, 30 November: so until section 36: a later search of mine met 3204966 of 16777216 for twenty-four marks, where this marking has 3203380, and that later marking is the picture's row for twenty-four now]\n")
io.open('sec34-twenty.txt', 'w', encoding='utf-8').write(" [Added @@NOW@@ UTC, 30 November: section 36 has the value for twenty elements, β(20) = 109595/524288, given section 17's third text and texts of sections 30 to 35.]\n")
B = 'build_sec36.py'
rep(B, "s = after(s, old35('sec33-eighteen-a.txt'), 'sec33-twenty-a.txt')\n", "s = after(s, old35('sec33-eighteen-a.txt'), 'sec33-twenty-a.txt')\ns = after(s, \"and that is the picture's row for twenty-four marks\", 'sec33-row24.txt')\ns = after(s, '\"does not go through as written at q = 11\".', 'sec34-twenty.txt')\n", 'words 15: two new brackets')
rep(B, "with dated brackets in\nsections 17, 18, 21, 30, 31, 33 and 35,", "with dated brackets in\nsections 17, 18, 21 and 30 to 35,", 'words 16: the head of the builder')
# (the words reader's finding 23, a pair that my parser did not read, was made by hand right after this program ran: in front-row36.txt
#  "one for each first split that the table text had left open as returned" -> "one for each of the four other first splits that the table text had left open as returned")
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
print(len(done), 'replacements made:'); [print('  ', d) for d in done]

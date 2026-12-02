"""The reader of section 44 (1 December 2026): checks of its own findings.
(1) every Old stands exactly once in the source file named; (2) every quotation used in a New stands in the record
named; (3) the numbers that the findings state, from the outputs and lists; (4) counts of the findings by mark.
Reads only.  usage: check_reader44.py"""
import glob, json, os, re
H = os.path.expanduser
D = H('~/pq2/rule-drafts/round-sec44/'); E = H('~/lean/lift-check/even/'); RN = E + 'round-n24/'; SH = E + 'shapes/'
def rd(p): return open(p, encoding='utf-8').read()
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '').replace('*', '')
S, P, I, O = 'section-44.draft.md', 'pieces44.md', 'index-line44.txt', 'owner-note44.txt'
SRC = {k: rd(D + k) for k in (S, P, I, O)}

F = []   # (number, mark, source, old, new)
def add(num, mark, src, old, new): F.append((num, mark, src, old, new))

# ---------------- REQUIRED
add(1, 'REQUIRED', S,
    "What this is worth: for twenty-four the search finds its known case; from twenty-six on the runs were too short.",
    "What this is worth. For twenty-four the search found its known case in the tests above and nowhere in these lists: the twelve runs for twenty-four (the pattern at the first split of the main row and of the first splits (16,4,4), (14,6,4), (12,6,6); the second pattern at the level of the tests) ended at 3173076 to 3201132, every one below section 42's 3205812, and the three with (16,4,4) at 3196948 or less, where the plan has section 36's 3204966 from below for that row. From twenty-six on the runs were too short, and no run with a pattern reached its size's number: only controls did (one of two for twenty-six and for twenty-eight, both for thirty and for thirty-two).")
add(2, 'REQUIRED', S,
    "rest on arguments that referee n24b drew in its report (its Fact P and three steps), which the author wrote out and checked and which referee n24a then read as new: \"Step 3 holds whole with fillings, so 27616 and 26984 are the largest values\" (derived, by its account, twice in its session: by itself and by a copy of itself).",
    "rest on arguments that referee n24b drew in its report (its Fact P and three steps, and for 27616 and 26984 also an argument of one of its copies on the higher levels of 5), which the author wrote out and checked, with one step filled and one hypothesis added (referee n24b: \"Both alterations are right and were needed\"). Referee n24a read them as new at its second look, as the author had written them (\"hold as written\"; 28552 and 27096 rest on these), and with them the last step, which the author had left unchecked in one case, in the form of referee n24b's first report: \"Step 3 holds whole with fillings, so 27616 and 26984 are the largest values\" (six fillings and one correction of its own; derived, by its account, twice in its session: by itself and by a copy of itself). As the author then wrote that step out (Proposition P24 (iii)), referee n24a alone has read it, at its third look, and in the final text's words \"this is a reading by one of the two who derived it\"; referee n24b has had no look since. Two cases of that proof are tight (the final text: \"one signing more in (S0) or in (S10) would break them\"), and of the signings that (S10) counts referee n24a says at its third look: \"no count by anyone has met a signing of the second kind\". So 27616 and 26984 are met by counts, and that nothing lies above them rests on a proof that one referee has read as written, itself the author of six of its steps; it also takes one of that referee's own offers (Proposition A24′).")
add(3, 'REQUIRED', S,
    "Three smaller statements are referee n24a's offers, read as new by referee n24b. No referee read the proofs inside the earlier texts again, and the author read few of the quoted numbers in place (its part 4 says which); referee n24b looked each of them up:",
    "Three smaller statements are referee n24a's offers, read as new at referee n24b's second look, by a copy of that referee as its report has it (\"One copy of me did point 4\"). Of the proofs inside the earlier texts the referees read few (referee n24a itself: N22's proofs of its Proposition O6 and of one clause of its Lemma A22; a copy of it: N22's S22, F22, A22, R16 and O6, Q3's Remark 6.1, T13's Lemma A7, T23's Proposition C22′; a copy of referee n24b: N22's) and took the rest as statements, among them the refereed 8 and 32 that the text takes since the reports (referee n24b at its first look: \"Not read by anyone here: R14a's and T18's proofs\"; at its second it read R14a's proof at its lines on the two kinds). The author read few of the quoted numbers in place (its part 4 says which); a copy of referee n24b looked each of them up (\"looked up in place by a copy\"):")
add(4, 'REQUIRED', S,
    "Mine are the brief, the two multisets from below (section 43's), and this account.",
    "Mine are the brief, section 42's multiset from below (the other of the brief's two is the planner's: section 43), my counts of the two, and this account.")
add(4, 'REQUIRED', S,
    "These are the numbers that section 43's two multisets have (30928 each: section 43's counts, and the author's counter)",
    "These are the numbers that the two multisets of twenty-four elements from below have, section 42's and the planner's of section 43 (30928 each: section 43 has it from its reader's count, my brief also from my own, and the author's counter found it again)")
add(5, 'REQUIRED', O,
    "For twenty-four marks nothing was proved until this evening. Now one piece is.",
    "None of the fourteen pieces that the plan for twenty-four marks lists was proved until the evening of 1 December. Now the first is, given the earlier proved pieces that it names.")
add(5, 'REQUIRED', O,
    "It is one of fourteen pieces that the plan for twenty-four marks lists; the others are not begun, so",
    "The other thirteen are not begun, so")
add(5, 'REQUIRED', O,
    "found the planner's marking for twenty-four marks again from random starts",
    "found markings with the planner's count for twenty-four marks again from random starts, once I had told it where in the marking's structure the pattern goes")
add(6, 'REQUIRED', S,
    "By the lemma, in the author's words, \"beside one of the four full groups of (A7), 11 gives 8, 6 or 4 by its form and 13 gives at most 6, never beside signings of 11\": the guess is wrong as stated and right for the largest value (referee n24a's finding).",
    "By the lemma, in the final text's words, which are referee n24a's (its change 3: the author's own sentence had said it of every multiset, and in general both kinds occur in one multiset), \"beside one of the four full groups of (A7), 11 gives 8, 6 or 4 by its form and 13 gives at most 6, never beside signings of 11\": the guess is wrong as stated and right for the largest value (a remark of both referees; the 6 signings of the kind 13 and the value 30926 that refute it are the author's, as returned).")
add(7, 'REQUIRED', S,
    "on the known case, twenty-four elements on Z_42525 where the planner's multiset has 3206100,",
    "on the known case, twenty-four elements on Z_42525 where the planner's multiset has 3206100, with the first split (20,2,2) and the level given at which that multiset has the pattern (where the class of twenty parts as (8,6,6)),")
add(7, 'REQUIRED', S,
    "what I wrote before each small test and what came: `written-before.md`).",
    "what I wrote before each small test and what came: `written-before.md`). In every run of this section the tree of classes modulo the powers of 3 is given and does not change (the best tree of `tree3.py`, below a first split where I name one, or the start's): what moves is the residues at 5, 25 and 7 and, in the later forms, the places of the frozen elements in that tree.")
add(7.5, 'REQUIRED', S,
    "It is given the earlier texts that it names.",
    "It is given the earlier texts that it names, and several of its numbers are largest values over tables that a program of the author's runs through; each referee computed the tables of its part again with a program of its own.")
add(8, 'REQUIRED', S,
    "and 58 runs of it for twenty-four to thirty-two elements found nothing above the known counts.",
    "and two lists of 58 runs for twenty-four to thirty-two elements (34 with that pattern, 16 with a second pattern of my own reading, 8 controls without a pattern; 6 of the 58 stopped for lack of memory) found nothing above the known counts.")
add(9, 'REQUIRED', S,
    "For their second looks: 6, 2, 0.135.",
    "For their second looks: 6, 2, 0.135, with one item scored by what I had meant and not by its letter, as the score file says; by the letter (two bounds \"moved\", which they did once the last step was taken in) it is 3 and 0.235.")
add(9, 'REQUIRED', S,
    "Two more sheets are sealed for the list that is running (`expect-seeded-more.md`, `expect-long.md`).",
    "Two more sheets are sealed and not scored: `expect-seeded-more.md`, for a third list (`jobsC.txt`) that was not run as listed (its kinds of runs are in the list that is running, and the later sheet says that it is scored on those), and `expect-long.md` for the list that is running. The lemma's author reports that three of its searches for credits ran over files that my brief had told it not to open, among them files named `expect…` and `score…`: \"None of the three commands printed a line or a name from any such file\", and by its account this round's folder, where its sheet lay, was left out; in its words, \"Whoever weighs this text against a sealed sheet should know it.\"")
add(9, 'REQUIRED', P,
    "`jobsA.txt`, `jobsB.txt`, `jobsL.txt`,",
    "`jobsA.txt`, `jobsB.txt`, `jobsC.txt` (not run as listed), `jobsL.txt`,")
add(10, 'REQUIRED', P,
    "a search that takes pairs apart was begun the same evening; it has found nothing above these counts so far,",
    "a search that takes pairs apart was begun the same day; it is not the search of shapes that the planner advises, which is still not made; it has found nothing above these counts so far,")
add(10, 'REQUIRED', P,
    "that lemma is written and refereed since: 30928 is the largest number (section 44).",
    "that lemma is written and refereed since: on an odd modulus 30928 is the largest number, given the earlier texts that the lemma names (section 44).")
add(11, 'REQUIRED', P,
    "The lemma is a theorem given the earlier texts that it names; the searches' numbers are counts.",
    "The lemma is on paper, given the earlier texts that it names: one text with two referees, a part each, in two looks and one of them in a third; it is not in Lean and says nothing yet on β(24). The searches' numbers are counts of single multisets, and no theorems.")
add(11, 'REQUIRED', P,
    "two referees in two looks and one in a third, no gap found;",
    "two referees, a part each, in two looks and one in a third, no gap found;")
add(11, 'REQUIRED', P,
    "the author's three reports `report-n24.md`, `report-n24-after-referees.md`, `report-n24-last.md`, my three messages to it,",
    "the author's four reports `report-n24.md`, `report-n24-after-referees.md`, `report-n24-last.md`, `report-n24-final.md`, my three messages to it and my three to the referees (`message-*.txt`),")
add(12, 'REQUIRED', S,
    "By referee n24b's reading the text's Lemma O24 is a statement of U20 (section 41's round) one size up and its Lemma E24 is three statements of U20 made general; its Remark R18 is a lemma of T18 (section 35) with 40 for 32. The arguments that make the four last numbers exact are referee n24b's, with six fillings by referee n24a;",
    "By referee n24b's reading the text's Lemma O24 is a statement of U20 (section 41's round) one size up and its Lemma E24 is three statements of U20 made general (two of the three the author had named itself); by both referees' reading its Remark R18 is a lemma of T18 (section 35) with 40 for 32. The arguments that make four of the thirteen numbers exact are referee n24b's (one of them a copy's), with a step filled and a hypothesis added by the author and with six fillings and a correction by referee n24a;")
add(13, 'REQUIRED', S,
    "a search of shapes in the planner's sense is still not made.",
    "a search of shapes in the planner's sense is still not made, and of the plan's first step (single elements on moduli with 25 for every open row, \"and one look at 49\") the runs for twenty-four cover the main row and the first splits (16,4,4), (14,6,4) and (12,6,6), with three, one and one runs of ten minutes, and no modulus with 49.")
add(14, 'REQUIRED', I,
    "so nothing yet bounds β(24)",
    "so β(24) is still not known")
add(15, 'REQUIRED', S,
    "neither found a gap, and what they changed is credits, side numbers and one case that carries no signing.",
    "neither found a gap that changes a number of the lemma, and what they changed is, in the main, credits, side numbers, one case that carries no signing and one short sentence that said of every multiset what is proved beside four structures; six statements were added from the referees' own arguments.")
# ---------------- OFFERED
add(16, 'OFFERED', S,
    "several statements that the text called its own stand in earlier refereed texts in a sharper or equal form,",
    "several statements that the text called its own are earlier refereed statements one size up or made general, and one stands there in a sharper form,")
add(17, 'OFFERED', S,
    "which has found nothing above section 43's counts so far",
    "which has found nothing above the counts of sections 42 and 43 so far")
add(17, 'OFFERED', S,
    "A search for multisets with more bad signings than section 43's that can take pairs apart, on moduli with 25.",
    "A search that can take pairs apart, on moduli with 25, for multisets with more bad signings than those of sections 42 and 43.")
add(18, 'OFFERED', S,
    "and the other pattern runs made some fifty counts each.",
    "(two of the six at their first count, so that they made none; one after its whole time, in the count of its best multiset at the end) and the other pattern runs made 42 to 74 counts each.")
add(19, 'OFFERED', S,
    "Two things of the evening of 1 December,",
    "Two things of the late afternoon and the evening of 1 December (the first test of the searches began at 16:08 UTC by its files' times, before section 43 went up),")
add(20, 'OFFERED', S,
    "Plain walks found nothing, as the planner had said they would;",
    "Plain walks found nothing, as the planner had said of walks on residues (mine had the fanning moves and the exchanges that the plan names for such a walk, and not the score that it names);")
add(21, 'OFFERED', S,
    "by the two referees at their first looks, a part each;",
    "by the two referees at their first looks, a part each, in the form as returned (one list of forms mended since and sharper side numbers taken in: read at the second looks);")
add(22, 'OFFERED', S,
    "and 0.85 to every run printing its end)",
    "0.85 to every run printing its end, and 0.4 to a control for twenty-six reaching its number, which came)")
add(23, 'OFFERED', P,
    "the two referees' briefs, their five reports and folders, my messages,",
    "the author's four reports, the two referees' briefs, their five reports and folders, my messages,")
add(24, 'OFFERED', O,
    "read half each, twice, and one of them a third time for the last step.",
    "read half each, then looked a second time at what had changed and at each other's added arguments, and one of them a third time at the last step.")
add(24, 'OFFERED', O,
    "a longer list of 67 runs is going through the night.",
    "a longer list of 67 runs was running when this note was written.")
add(25, 'OFFERED', S,
    "and with it any ground for saying that the counts of sections 42 and 43 for twenty-six to thirty-two elements are the largest;",
    "and with it anything from this search on whether the counts of sections 42 and 43 for twenty-four to thirty-two elements are the largest (a search that finds nothing proves nothing of the kind);")
add(26, 'OFFERED', S,
    "and came down to the values met by an argument of one referee (below).",
    "and came down to the values met by arguments of one referee, with fillings by the other (below).")
add(27, 'OFFERED', S,
    "(32191 words), of 20:11 UTC;",
    "(32191 words), returned at 20:11 UTC (it gives 20:10 for its last putting together);")
add(28, 'OFFERED', S,
    "were the planner's expectation and my counts' (section 43);",
    "were the planner's expectation and the counts' from below (mine and section 43's reader's; section 43);")
add(29, 'OFFERED', P,
    "The texts on the rows are not begun.]",
    "The thirteen other texts of the plan's round are not begun.]")
add(30, 'OFFERED', S,
    "**no run ended above its size's number**,",
    "**no run ended above its size's number** (each END equal to its exact recount; no line of the six runs without an END is above it either),")

order = []
for f in F:
    if f[0] not in order: order.append(f[0])
F = [(order.index(f[0]) + 1,) + f[1:] for f in F]
# ---- (1) every Old exactly once in its source; no New already there
bad = 0
for num, mark, src, old, new in F:
    c = SRC[src].count(old)
    if c != 1: bad += 1; print('OLD COUNT', c, num, src, old[:70])
    if new in SRC[src]: bad += 1; print('NEW ALREADY THERE', num)
    if old == new: bad += 1; print('SAME', num)
# two Olds of one source must not overlap
for src in SRC:
    spans = sorted((SRC[src].index(o), SRC[src].index(o) + len(o), n) for n, m, s, o, w in F if s == src and SRC[src].count(o) == 1)
    for a, b in zip(spans, spans[1:]):
        if a[1] > b[0]: bad += 1; print('OVERLAP', src, a[2], b[2])
print('(1) Olds: %d replacements in %d findings; faults: %d' % (len(F), len({f[0] for f in F}), bad))

# ---- (2) quotations used in the News stand in the records
REC = {'FIN': norm(rd(RN + 'n24/result.final.md')), 'RA1': norm(rd(RN + 'report-referee-n24a.md')), 'RB1': norm(rd(RN + 'report-referee-n24b.md')),
       'RA2': norm(rd(RN + 'report-referee-n24a-2.md')), 'RB2': norm(rd(RN + 'report-referee-n24b-2.md')), 'RA3': norm(rd(RN + 'report-referee-n24a-3.md')),
       'PLAN': norm(rd(E + 'round24/plan/plan24.md')), 'RET': norm(rd(RN + 'n24/result.as-returned.md')), 'S43': norm(rd(H('~/pq2/rule/beyond-up-sets.md'))),
       'SC2': norm(rd(RN + 'score-second-looks-n24.md')), 'EX2': norm(rd(RN + 'expect-second-looks-n24.md')), 'XL': norm(rd(SH + 'expect-long.md'))}
QU = [('RB2', "Both alterations are right and were needed"), ('RA2', "hold as written"), ('RA2', "Step 3 holds whole with fillings, so 27616 and 26984 are the largest values"),
      ('FIN', "this is a reading by one of the two who derived it"), ('FIN', "one signing more in (S0) or in (S10) would break them"),
      ('RA3', "no count by anyone has met a signing of the second kind"), ('RB2', "One copy of me did point 4"),
      ('RB1', "Not read by anyone here: R14a's and T18's proofs"), ('RB1', "looked up in place by a copy"),
      ('RB1', "Read by a copy only, not by me: N22's proofs"), ('RB2', "R14a's proof of Fact E16 only at its lines on the two kinds"),
      ('RA1', "none, except N22's proof of Proposition O6 and (A7) of Lemma A22 (me), and Q3's Remark 6.1, T13's Lemma A7, N22's S22, F22, A22, R16, O6, T23's C22′ (copy Q)"),
      ('FIN', "beside one of the four full groups of (A7), 11 gives 8, 6 or 4 by its form and 13 gives at most 6, never beside signings of 11"),
      ('RA1', "beside one of the four full groups of (A7), 11 gives 8, 6 or 4 by its form and 13 gives at most 6, never beside signings of 11"),
      ('RA1', "both kinds occur in one multiset"), ('RB1', "Its guess that 13 does nothing is wrong as stated (6 signings, 30926) and right for the maximum"),
      ('RA1', "The text refutes this for 13 and should say so"),
      ('FIN', "None of the three commands printed a line or a name from any such file"), ('FIN', "Whoever weighs this text against a sealed sheet should know it."),
      ('FIN', "this round's folder was left out of every search"),
      ('PLAN', "and one look at 49"), ('PLAN', "From below only (16,4,4) is near: 3204966"), ('EX2', "27808 or 27240 moved"),
      ('SC2', "by its letter"), ('XL', "that sheet is scored on them"), ('S43', "Both multisets are the planner's"),
      ('RB1', "This argument is one of my copies' and unread."), ('RA2', "holds whole, with six fillings; one phrase is wrong as worded"),
      ('RB1', "The text credits 10 (iv) and 14 (E3) but not (v)."), ('FIN', "(both referees"),
      ('S43', "the signings whose signs do not add up to 0 and that are bad at some power of 3 number at most D(m)"),
      ('FIN', "between 20:10 UTC (my first file of this revision) and 20:10 UTC"), ('FIN', "and one program of tables (`tab24.py`), whose every quoted number is asserted"),
      ('RA1', "enumerates every structure itself. Every number of the text and of `tab24.out` in my part agrees"), ('RB1', "are written from the text's definitions, not the author's code")]
qbad = 0
for k, q in QU:
    if norm(q) not in REC[k]: qbad += 1; print('QUOTE NOT FOUND', k, q[:80])
print('(2) quotations and record words looked up: %d; not found: %d' % (len(QU), qbad))
print('    the 11/13 sentence in the text as returned:', norm("beside one of the four full groups of (A7), 11 gives 8, 6 or 4 by its form and 13 gives at most 6, never beside signings of 11") in REC['RET'])

# ---- (3) numbers
BASE = {int(k): v['count'] for k, v in json.load(open(SH + 'baselines.json')).items()}
jobs = [l.split() for f in ('jobsA.txt', 'jobsB.txt') for l in open(SH + f) if l.strip()]
kinds = {'control': 0, 'second': 0, 'first': 0}; ends = {}; noend = []; counts32 = []
for j in jobs:
    name = j[-1]; m = int(j[0]); kind = 'control' if 'nopattern' in j else 'second' if any(x.startswith('core=2') for x in j) else 'first'; kinds[kind] += 1
    t = rd(SH + name + '.out'); e = re.search(r'END best (\d+); EXACT (\d+) \((\w+)\)', t)
    if not e: noend.append((name, len(t), os.path.getsize(SH + name + '.err'))); continue
    assert e.group(3) == 'EQUAL'; ends.setdefault(m, []).append((kind, int(e.group(2)), name, j))
    c = re.search(r'counts made (\d+)', t)
    if m == 32 and kind != 'control': counts32.append(int(c.group(1)))
print('(3) runs:', len(jobs), kinds, '; without END:', len(noend), noend)
v24 = [x[1] for x in ends[24]]; print('    twenty-four: %d runs, ENDs %d to %d; all below 3205812: %s' % (len(v24), min(v24), max(v24), all(v < 3205812 for v in v24)))
print('    twenty-four with (16,4,4):', sorted(x[1] for x in ends[24] if x[3][2] == '16,4,4'), '; rows:', sorted({(x[3][2], x[3][3], x[0]) for x in ends[24]}))
for m in (26, 28, 30, 32):
    pat = [x[1] for x in ends[m] if x[0] != 'control']; con = [x[1] for x in ends[m] if x[0] == 'control']
    print('    %d: number %d; best run with a pattern %d (below: %s); controls at the number: %d of %d' % (m, BASE[m], max(pat), max(pat) < BASE[m], sum(1 for c in con if c == BASE[m]), len(con)))
print('    thirty-two, counts made by the runs with a pattern that ended:', sorted(counts32))
hits = []
for f in sorted(glob.glob(SH + '[ghij]24-*.out')):
    e = re.search(r'END best (\d+); EXACT (\d+) \((\w+)\); (\d+) different values', rd(f))
    if e and int(e.group(2)) == 3206100: hits.append((os.path.basename(f)[:-4], int(e.group(4))))
print('    tests that ended at 3206100, with their numbers of different values:', hits)
heads = {os.path.basename(f)[:-4]: re.search(r'tree \[\(24, \((\d+, \d+, \d+)\)\).*? level (\d+) ', rd(f).split('\n')[0]).groups() for f in sorted(glob.glob(SH + '[ghij]24-?.out'))}
print('    first split and level of the tests g24, h24, i24, j24:', sorted(set(heads.values())))
p = [0.95, 0.2, 0.9, 0.4, 0.8, 0.6]
for o in ([1, 0, 1, 1, 1, 0], [1, 1, 1, 1, 1, 0]): print('    second-look sheet, outcomes', o, ': wrong side', sum(1 for a, b in zip(p, o) if (a < 0.5) == (b == 1)), 'Brier %.3f' % (sum((a - b) ** 2 for a, b in zip(p, o)) / 6))
print('    files: messages %d, author\'s reports %d, referees\' reports %d' % (len(glob.glob(RN + 'message-*.txt')), len(glob.glob(RN + 'report-n24*.md')), len(glob.glob(RN + 'report-referee-*.md'))))
print('    jobsC outputs on file:', len(glob.glob(SH + 'n2*')) + len(glob.glob(SH + 'n3*')), '; lines of jobsC.txt:', len([l for l in open(SH + 'jobsC.txt') if l.strip()]))
print('    oldest test file of the searches:', min((os.path.getmtime(f), os.path.basename(f)) for f in glob.glob(SH + 'c20-*.err'))[1])

# ---- (4) counts of findings
req = sorted({f[0] for f in F if f[1] == 'REQUIRED'}); off = sorted({f[0] for f in F if f[1] == 'OFFERED'})
assert not set(req) & set(off) and req + off == list(range(1, len(req) + len(off) + 1))
print('(4) findings: %d REQUIRED (%d replacements), %d OFFERED (%d replacements)' % (len(req), sum(1 for f in F if f[1] == 'REQUIRED'), len(off), sum(1 for f in F if f[1] == 'OFFERED')))
print('    replacements by source:', {s: sum(1 for f in F if f[2] == s) for s in (S, P, I, O)})

print()
for num, mark, src, old, new in F:
    print('#%d %s %s\nOld: ``%s``\nNew: ``%s``\n' % (num, mark, src, old, new))

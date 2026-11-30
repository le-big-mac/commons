"""R866, after the two third looks: the first referee's A (required), B, C (offered) are read from its report (between double backticks),
the second referee's A, B (required), C, D, E (offered) from its data file repl3.py (strings only: the file is parsed, not run).
Each Old must stand exactly once in the text as at the last replacements.  Then my own sentences on who has read what.  usage: repl_third.py HH:MM"""
import re, ast, sys
END = sys.argv[1]
T = open('result.md').read()
A3 = open('/home/agent3/lean/lift-check/even/round20/report-referee-r866a-3.md').read()
B3 = open('/home/agent3/lean/lift-check/even/round20/report-referee-r866b-3.md').read()
A3q, B3q = A3.replace('**', ''), B3.replace('**', '')
pat = re.compile(r"\*\*([A-C]) \((REQUIRED|OFFERED).*?\*\*\s*Old: ``(.*?)``\s*New: ``(.*?)``", re.S)
RA = {m.group(1): (m.group(2), m.group(3), m.group(4)) for m in pat.finditer(A3[A3.index('## Replacements'):])}
assert sorted(RA) == ['A', 'B', 'C'] and [RA[k][0] for k in 'ABC'] == ['REQUIRED', 'OFFERED', 'OFFERED'], RA.keys()
tree = ast.parse(open('/home/agent3/lean/lift-check/even/round20/referee-r866b/repl3.py').read()); ns = {}
def ev(e):
    if isinstance(e, ast.Constant) and isinstance(e.value, str): return e.value
    if isinstance(e, ast.Name) and e.id in ns: return ns[e.id]
    if isinstance(e, ast.BinOp) and isinstance(e.op, ast.Add): return ev(e.left) + ev(e.right)
    raise ValueError(ast.dump(e))
RB = {}
for node in tree.body:
    if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id != 'R': ns[node.targets[0].id] = ast.literal_eval(node.value)
    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call) and getattr(node.value.func, 'attr', '') == 'append':
        v = [ev(e) for e in node.value.args[0].elts]; RB[v[0]] = (v[1], v[2], v[3])
assert sorted(RB) == ['A', 'B', 'C', 'D', 'E'] and [RB[k][0] for k in 'ABCDE'] == ['REQUIRED', 'REQUIRED', 'OFFERED', 'OFFERED', 'OFFERED']
for k, (kind, old, new) in RB.items(): assert old in B3 and new in B3, k          # the data file against the report
for name, R in (('first', RA), ('second', RB)):
    for k, (kind, old, new) in R.items(): assert T.count(old) == 1, (name, k, T.count(old))
log = []
def rep(old, new, what):
    global T
    assert T.count(old) == 1, (what, old[:60], T.count(old)); T = T.replace(old, new); log.append(what)
def qa(s): assert s in A3q, s; return '"' + s + '"'
def qb(s): assert s in B3q, s; return '"' + s + '"'
OLDGIVEN = RA['A'][1]
# ---- required
rep(RA['A'][1], RA['A'][2], "the first's A (required): the \"Given\" of Remark S1")
rep(RB['A'][1], RB['A'][2], "the second's A (required): the Corollary")
RECON = (" (The \"Given\" of the remark now names all of these: the first referee completed it at its third look (its replacement A, its own omission). \"Beyond its 'Given'\" in this note means beyond the \"Given\" as it stood at the second looks, which named only Lemma S866⁺ (e), (f) with Claims K and K′, Lemma S866 (b), first clause, and, for the last two sentences, the table text's Remark R2 and Remark R1 (i); the \"Given\" as it now stands and this note name the same things: the cover (R0), (R4) with Lemma III866 for the numbers of the row, |N′(B)| ≤ 2178 for the 34406, and Theorem R866⁺ (iv) for the last sentence.)")
assert "Lemma S866⁺ (e), (f) with Claims K and K′; Lemma S866 (b), first clause; for the last two sentences T20's Remark R2 and Remark R1 (i) (final text)" in OLDGIVEN
rep(RB['B'][1], RB['B'][2] + RECON, "the second's B (required): my note after Remark S1, with one sentence of mine after it")
# ---- offered
rep(RA['B'][1], RA['B'][2], "the first's B (offered): the note after clause (v)")
rep(RA['C'][1], RA['C'][2], "the first's C (offered): the proof line of clause (v)")
rep(RB['D'][1], RB['D'][2], "the second's D (offered): who has read Remark S1")
rep(RB['E'][1], RB['E'][2], "the second's E (offered): who has read the Corollary")
# the second's C is not taken (see part 8)
# ---- my own sentences on who has read what
V1, V2 = qa("In short. Clause (v) holds as written."), qa("The case split is complete.")
MAYA = qa("May it stand? Yes: clause (v) with its proof line may stand as it is, and Remark S1 with the author's two notes may stand after replacement A.")
S1B, ALL = qb("Remark S1: holds as written."), qb("all 623"); COR = qb("It says no more than follows.")
NOFB = qb("Nothing fails. Remark S1 holds as written, clause (v) and its note are right, and the Corollary says what follows once one clause is made exact.")
MAYB = qb("After replacements A and B, what I read as new (Remark S1 with its note, the Corollary as redrawn) and my clause (v) as made may stand as they are.")
assert "| one full group (12,2,2,2,2) with both unions large | 623 |" in B3
rep("**Not read as new by another referee:** clause (v) of Theorem R866⁺ (the second referee's) and Remark S1 (the first referee's), both new at the second looks; each has been read by the referee who drew it and by me, and a short look at each by the other referee follows.",
    "**New at the second looks, and since read as new by the other referee at a third, short look:** clause (v) of Theorem R866⁺ (the second referee's), by the first referee: " + V1 + " " + V2 + " Remark S1 (the first referee's), by the second: " + S1B + " (of its counts: 623 multisets that are one full group (12,2,2,2,2) with both unions large, T_Y = T_Z = ∅ in " + ALL + "). The Corollary as redrawn, by the second referee, against the final table text: " + COR + " The third looks in their own words: the first referee: " + MAYA + " The second: " + NOFB + " and " + MAYB + " Their three required replacements are made (part 8). (At the last replacements this passage began \"Not read as new by another referee:\" and said of clause (v) and Remark S1: \"each has been read by the referee who drew it and by me, and a short look at each by the other referee follows.\")",
    "part 0, the passage on what was not read as new")
rep("Each second look says in its last section what it did not read.", "Each second look and each third look says in its last section what it did not read.", "part 0, what the looks did not read")
rep("(v) and Remark S1 once more by a referee, and the rest by nobody else.", "(v) and Remark S1 once more by a referee (done: the third looks), and the rest by nobody else; the replacements after the third looks are held against the two third-look reports by the coordinator's program and read by nobody else.", "part 0, who reads the changes")
rep("except clause (v) of Theorem R866⁺ and Remark S1, which are new at the second looks: part 0)", "except clause (v) of Theorem R866⁺ and Remark S1, which are new at the second looks and were read as new by the other referee at a third, short look: part 0)", "the heading of the added statements")
rep("clause (v), added at the second look, is the second referee's and has been read by it and by me only (at the second looks, of (i) to (iv): \"read by nobody else\").**",
    "clause (v), added at the second look, is the second referee's; read since, as new, by the first referee at a third, short look (" + V1 + " " + V2 + ") (at the last replacements: \"has been read by it and by me only\"; at the second looks, of (i) to (iv): \"read by nobody else\").**", "the head of Theorem R866+")
rep("Clause (v) is new at the second looks: it has been read by the second referee, who drew it, and by me, and will have one short look by the first referee.",
    "Clause (v) is new at the second looks: it was read by the second referee, who drew it, and by me, and since, as new, by the first referee at a third, short look (" + V1 + ") (at the last replacements this sentence ended: \"and will have one short look by the first referee\").", "the note after clause (v)")
rep("and the unwritten step that X is the four classes of two).**)", "and the unwritten step that X is the four classes of two).** Both have since been read as new by the other referee at a third, short look, and stand: part 0.)", "part 6")
start = open('start-third.txt').read().split()[3][:5]
rep("(by command, when the last change was made).", "(by command, when the last change was made). The replacements after the two third looks were made between " + start + " UTC (the time written by my first command into `start-third.txt`) and " + END + " UTC (by command, when they were applied).", "part 0, the time sentence")
P8 = ("\n**The third looks: three replacements.** The first referee's third look is `round20/report-referee-r866a-3.md` (its replacements A, B, C), the second's `round20/report-referee-r866b-3.md` (A to E). `repl_third.py` reads each Old and New from the first report and from the second referee's data file, asserts that each Old stood exactly once in the text as at the last replacements (`result.after-last-replacements.md`, untouched), and replaces word for word; `result.changes-after-third-looks.diff` is the difference. "
 "*Required.* The first's A (the \"Given\" of Remark S1, that referee's own omission): made word for word. The second's A (the Corollary: Theorem R866⁺ (i) takes from the table text the Rules (R0), (R4) too): made word for word. The second's B (my note after Remark S1: all three sentences after the proof use more than its \"Given\"): made word for word, with one sentence of mine after it, because the first's A and the second's B speak of the same thing from two sides: the \"Given\" now names what the note says the three sentences use, and my sentence says that \"beyond its 'Given'\" in the note means the \"Given\" as it stood at the second looks. "
 "*Offered.* The first's B (the note after clause (v): what the 34084 is given) and C (the proof line of (v): the comparison with 2244 and 2308): taken, word for word. The second's D and E (who has read Remark S1 and the Corollary since): taken, word for word. The second's C (the Corollary: \"as it now stands there (the numbers marked § of its Theorem A20)\"): not taken: of the final table text I read part 0, which the proof of the Corollary quotes, and not its Theorem A20, so the clause would say more than I read; it stays the second referee's, in its report. "
 "*Of my own:* the sentences that said that clause (v) and Remark S1 had been read only by the referee who drew each and by me, and that a short look by the other referee follows, are brought up to date, each keeping what it said before (part 0; the heading of the added statements; the head of Theorem R866⁺ and the note after clause (v); part 6); one sentence on the time in part 0; these lines. No number changed.\n")
T = T.rstrip('\n') + '\n' + P8
open('result.md', 'w').write(T)
for x in log: print('made:', x)
print('made: %d; the time written: %s to %s' % (len(log), start, END))

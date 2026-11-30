"""R866, the last replacements: the first referee's R1 to R12 are read from its second-look report (each between double backticks),
the second referee's 1 to 19 from its data file repl2.py (strings only: the file is parsed, not run).  Each Old must stand exactly once.
Places asked for by both reports are made once (see part 8 of the text)."""
import re, ast
T = open('result.md').read()
A = open('/home/agent3/lean/lift-check/even/round20/report-referee-r866a-2.md').read()
Brep = open('/home/agent3/lean/lift-check/even/round20/report-referee-r866b-2.md').read()
pat = re.compile(r"\*\*R(\d+) \((REQUIRED|OFFERED[^)]*)\)[^*]*\*\* Old: ``(.*?)`` → New: ``(.*?)``", re.S)
RA = {int(m.group(1)): (m.group(2), m.group(3), m.group(4)) for m in pat.finditer(A)}
assert sorted(RA) == list(range(1, 13)), sorted(RA)
tree = ast.parse(open('/home/agent3/lean/lift-check/even/round20/referee-r866b/repl2.py').read()); ns = {}
def ev(e):
    if isinstance(e, ast.Constant) and isinstance(e.value, str): return e.value
    if isinstance(e, ast.Name) and e.id == 'M': return ns['M']
    if isinstance(e, ast.BinOp) and isinstance(e.op, ast.Add): return ev(e.left) + ev(e.right)
    raise ValueError(ast.dump(e))
RB = {}
for node in tree.body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', '') == 'M': ns['M'] = ast.literal_eval(node.value)
    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call) and getattr(node.value.func, 'attr', '') == 'append':
        v = [ev(e) for e in node.value.args[0].elts]; RB[int(v[0])] = (v[1], v[2], v[3])
assert sorted(RB) == list(range(1, 20)), sorted(RB)
for k, (kind, old, new) in RB.items():           # the data file against the report: every line of every Old and New stands in the report
    for part in (old.split('\n') + new.split('\n')):
        assert part == '' or part in Brep, (k, part[:60])
for k, (kind, old, new) in list(RA.items()) + list(RB.items()): assert T.count(old) == 1, ('Old not exactly once', k, old[:60], T.count(old))
log = []
def rep(old, new, what):
    global T
    assert T.count(old) == 1, (what, old[:60], T.count(old)); T = T.replace(old, new); log.append(what)
MINE = " (The first referee counted this multiset again too at its second look: 218824 bad signings, 34068 = 27232 + 4544 + 452 + 1840 outside \"sum 0\"; and I counted it at the last replacements, with the same numbers: part 3.)"
# ---- the places that both reports ask for
assert RA[1][1] == RB[1][1] and RA[2][1] == RB[2][1] and RA[5][1] == RB[11][1] and RA[6][1] == RB[12][1] and RA[4][1] == RB[9][1] and RA[9][2] == RB[13][2] and RA[9][1] == RB[13][1]
rep(RB[1][1], RB[1][2] + MINE, 'part 0, the lower end: the second\'s 1 (= the first\'s R1), with one sentence added')
rep(RB[2][1], RB[2][2] + " (Both referees counted this multiset at their second looks, each with its own counter, and I counted it after them: part 3. Clause (v) is new at the second looks: it has been read by the second referee, who drew it, and by me, and will have one short look by the first referee. Of (12,2,2,2,2) it says \"at most 34084\"; Remark S1 below, the first referee's and also new at the second looks, has |S′| ≤ 452 there in place of the 468 that (v) uses, and so, given the same Remark R2, exactly 34068: the 34084 of (v) is given Lemma S866⁺ (f) and Remark R2 only, the 34068 is given Remark S1 as well, and where both are given the smaller number stands.)", 'Theorem R866+, last sentence and clause (v): the second\'s 2 (= the first\'s R2), with a sentence added')
rep(RB[3][1], RB[3][2], 'the second\'s 3')
rep(RA[3][1], RA[3][2], 'part 7: the first\'s R3 (the second\'s 10 asks for the same place)')
rep(RB[9][1], RB[9][2], 'Theorem R866, the best multiset: the second\'s 9 (= the first\'s R4)')
rep(RA[5][1], RA[5][2], 'Remark L3, the clause on 448: the first\'s R5 (= the second\'s 11)')
rep(RB[12][1], RB[12][2], 'Remark L3, "Given": the second\'s 12 (it names more than the first\'s R6)')
rep(RB[13][1], RB[13][2], 'Remark L5, "Given": the second\'s 13 (= the first\'s R9, offered)')
# ---- the other required ones, word for word
rep(RA[7][1], RA[7][2], 'the first\'s R7')
for k in (4, 5, 6, 7, 8, 14, 15, 16): rep(RB[k][1], RB[k][2], 'the second\'s %d' % k)
# ---- offered ones taken
rep(RA[8][1], RA[8][2], 'the first\'s R8 (offered)')
rep(RA[10][1], RA[10][2], 'the first\'s R10 (offered)')
rep(RB[17][1], RB[17][2] + " [and by the first referee's count and by mine: part 3]", 'part 3, the row for (f): the second\'s 17 (offered; the first\'s R11 asks for the same place)')
rep(RB[18][1], RB[18][2], 'the second\'s 18 (offered)')
rep(RB[19][1], RB[19][2], 'the second\'s 19 (offered)')
S1NOTE = "\n\n(Remark S1 was taken at the last replacements, word for word as the first referee's second look gives it (its R12). My check: I read its proof line by line and found each step sound; one step it does not write out: that X is the four classes of two and Y, Z lie in the class of twelve (each large union has at most two elements in each class of two and so at least six in the class of twelve: its sizes are (6,2,2,2,2) and it contains the four classes of two; these eight elements lie in both unions, so they are X). Its last sentence uses, beyond its \"Given\", Lemma III866 with the cover of Theorem R866 and Theorem R866⁺ (iv) for (4,4,4,4,4) (34020). Asserted by a program of mine (`test_s866.py`, family \"s12\": part 3): T_Y = T_Z = ∅ on every multiset built that is one full group (12,2,2,2,2) with both unions large, |S′| ≤ 452 on every multiset of every family, 452 met. **Remark S1 is new at the second looks: read by the first referee, who drew it, and by me; one short look by the second referee follows.** Two numbers now stand for one full group (12,2,2,2,2): Theorem R866⁺ (v) has \"at most 34084\" (given Lemma S866⁺ (f)'s 468 and the table text's Remark R2), Remark S1 has \"at most 34068, and that occurs\" (given in addition its own T_Y = T_Z = ∅); both are true bounds, and given Remark S1 the 34084 is not attained. Likewise (i): 34422 given Lemma S866⁺, 34406 given Remark S1 as well.)"
rep(RA[12][1], RA[12][2] + S1NOTE, 'the first\'s R12 (offered): Remark S1 taken, with a note of mine after it')
# ---- part 0, the rest of the paragraph on the other texts (the coordinator's word)
rep("Four other texts, each by one instance, each given Lemma N20, each as returned: (16,2,2) closed at 34434 exactly (three reports: no gap); (8,8,4) at 34044, (12,4,4) at 34368, (10,6,4) at 34422 (under refereeing). If these stand with this text, no first split is left open.",
    "The texts on the other rows, each given Lemma N20, as the coordinator reports them at the last replacements: of the two texts on (16,2,2) one is final and the other is at its last replacement (at most 34434, which occurs; their four referees, two looks each, found no gap in a proof of a bound); the text on (8,8,4) has been revised after one report without a gap and is at its second reading (34044; its exact number is open); the texts on (12,4,4) and (10,6,4) have had two first reports each, without a gap, and are revised or being revised. Only the table text and one text on (16,2,2) are final. If these stand with this text, no first split is left open.", 'part 0: the other texts, by the coordinator\'s word')
# ---- the Corollary and its proof, redrawn on the final table text
lines = T.split('\n')
ic = [i for i, l in enumerate(lines) if l.startswith("**Corollary (given also T20's Theorem A20, as returned).**")]; assert len(ic) == 1
old_first = "A multiset of twenty elements with more than 219190 bad signings, if there is one, has one of the four first splits (10,6,4), (16,2,2), (12,4,4), (8,8,4); and with the brief's line on (16,2,2) (R16a with Lemma N20), one of (10,6,4), (12,4,4), (8,8,4)."
assert lines[ic[0]].count(old_first) == 1
lines[ic[0]] = ("**Corollary (given also Theorem A20 of the table text in its final form, `round20/t20/result.final.md`).** (Redrawn at the last replacements, at the coordinator's request, on the table text's final form; the second referee's second look says: \"The Corollary given the final table text (40 rows closed there) was not redrawn.\" This redrawing has been read by nobody but me.) The final table has 40 of its 44 first splits closed, (8,8,4) among them by its Theorem R884, and four open: (16,2,2), (8,6,6), (10,6,4), (12,4,4). Theorem R866⁺ (i), which takes from that text only |N′(B)| ≤ 2178, closes (8,6,6). So **a multiset of twenty elements with more than 219190 bad signings, if there is one, has one of the three first splits (16,2,2), (10,6,4), (12,4,4).** [As it stood, on the table text as returned: \"" + old_first + "\" The second clause there rested on a line of the brief's author that no referee had read; the first clause was changed after the reports (the first referee's change 4, the second's change 6).] The texts on these three first splits are named in part 0, as the coordinator reports them; I have refereed none and lean on none: if they stand with this text and the table text, no first split is left open; I draw nothing from that here.")
ip = [i for i, l in enumerate(lines) if l.startswith("**Proof of the Corollary.**")]; assert len(ip) == 1
old_proof = lines[ip[0]]; assert old_proof.endswith('∎')
lines[ip[0]] = "**Proof of the Corollary.** (Redrawn at the last replacements.) Part 0 of the table text's final form: \"the table now stands at 40 rows closed and 4 open: (16,2,2): 35538, (8,6,6): 35380, (10,6,4): 35236, (12,4,4): 34872\", the row (8,8,4) being closed there by its Theorem R884; Theorem R866⁺ (i) gives at most 34422 ≤ 34434 for (8,6,6), given of that text the Rules (R0), (R4) and |N′(B)| ≤ 2178. [As it stood: \"" + old_proof[len("**Proof of the Corollary.** "):-2].strip() + "\"] ∎"
T = '\n'.join(lines); log += ['the Corollary redrawn', 'the proof of the Corollary redrawn']
open('result.md', 'w').write(T)
for x in log: print('made:', x)
print('replacements made: %d' % len(log))

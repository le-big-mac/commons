"""R1264, the last replacements after the second looks: exact-string replacements in the part files (each Old must occur
exactly once; nothing is written unless all do), then the account of the readings.  Text only; computes nothing."""
import io
files = {}
def get(f):
    if f not in files: files[f] = io.open(f, encoding='utf-8').read()
    return files[f]
done = []
def rep(tag, f, old, new):
    s = get(f); c = s.count(old)
    assert c == 1, (tag, f, c)
    files[f] = s.replace(old, new); done.append(tag)
def insert_before_given(tag, head, text, f='part1.md'):
    s = get(f); i = s.find(head); assert i >= 0 and s.count(head) == 1, (tag, head)
    j = s.find('*Given:', i); k = s.find('\n', i)
    assert 0 <= j < k, (tag, 'no Given in the paragraph')
    files[f] = s[:j] + text + ' ' + s[j:]; done.append(tag)
def append_to_paragraph(tag, head, text, f='part1.md'):
    s = get(f); i = s.find(head); assert i >= 0 and s.count(head) == 1, (tag, head)
    k = s.find('\n', i)
    if k < 0: k = len(s)
    files[f] = s[:k] + ' ' + text + s[k:]; done.append(tag)
# ---------- the four REQUIRED replacements ----------
rep('A-R1', 'part8.md', "Nothing of the text as returned was removed without a trace: where a sentence is replaced, the old words stand beside the new ones.",
    "Where a sentence is replaced, the old words stand beside the new ones, with one exception: Remark L is rewritten as a whole, and four clauses of it as returned do not stand beside it. Two are gone: \"so clause (b) of Lemma A22 does not exclude the heavy list\", and the clause on my short search with |S′ ∪ N′(B)| = 9152, whose count stands in part 3 (8). Two stand elsewhere only: \"found with the coordinator's search program\" (part 5) and \"the like of R1064's Lemma C\" (part 7).")
rep('A-R2', 'part1.md', "| 1 | 3400 | Lemma B22 (1) (the same number as T20's Remark R4′) |",
    "| 1 | 3400 | Lemma B22 (1) (so Lemma N) with N16 (e) (136) and N18 (544): 21·136 + 544 (the same number as T20's Remark R4′) |")
rep('B-R1', 'part1.md', "a statement of a final text, read there at the second looks by both its referees",
    "a statement of a final text, which itself rests on cases of the PROOF of T12's Lemma N12; T14 has three referees, and by its own heading the statement was read at the second looks by the first with its proof (\"holds as written\") and by the second for its wording and its use in T14's row (10,2,2)")
rep('B-R2', 'part1.md', "on top of statements of final texts alone (no remark of a referee, no Lemma B22)",
    "on top of statements of final texts and of T20's proof of its (R4), which T20 states for twenty elements and which is read here for the sizes (12,6,4) (no remark of a referee, no Lemma B22)")
# ---------- the thirteen OFFERED replacements, all taken word for word ----------
rep('A-O1', 'part1.md', "| 3022 | Lemma B22 (2): T16's Lemma N16 (a), (e) |", "| 3022 | also Lemma B22 (2): T16's Lemma N16 (a) |")
rep('A-O2', 'part1.md', "T16's Lemma N16 (b), (c), (d) (if E_5 ≠ ∅",
    "T16's Lemma N16, the head of its statement (N′ = N_5 ∪ E_5 ∪ N_7c ∪ N_7x ∪ N_11 ∪ N_13, with the definitions of these sets) and its (b), (c), (d) (if E_5 ≠ ∅")
rep('A-O3', 'part1.md', "(The same number bounds, in case (C2a), the subset P⁺ of Remark P's set: the pairs with no common divisor prime to 3 at which both parts are bad.)",
    "(The same number bounds, in case (C2a), the subset P⁺ of Remark P's set: the pairs with no common divisor prime to 3 at which both parts are bad. This sentence and the last sentences of the proof are mine, not the referee's; P⁺ and the set of the pairs that come from III° are two subsets of Remark P's set, and neither is said to contain the other.)")
rep('A-O4', 'part1.md', "(96 for 118 if N_5 = ∅: a referee's remark, read there by its own author only)",
    "(96 for 118 if N_5 = ∅: a referee's remark, written out and checked by T16's author and read again only by the referee whose it is)")
rep('A-O5', 'part1.md', "and 8172 with a structure of 7 (833112 bad signings). (3)",
    "and 8172 with a structure of 7 (833112 bad signings); so clause (b) of Lemma A22 does not exclude the heavy list, and neither does (b⁺). (3)")
rep('B-O3', 'part0.md', "Lemma A22 on top of statements of final texts.", "Lemma A22 on top of statements of final texts, T20's (R4) read for twenty-two elements by its proof.")
rep('B-O4', 'part0.md', "closes already at 131394 on statements of final texts with Lemma A22",
    "closes already at 131394 on statements of final texts (T20's (R4) read for twenty-two elements by its proof) with Lemma A22")
rep('B-O5', 'part1.md', "*Given: Lemma B22 with its proof; T16's Remark N16′", "*Given: Lemma B22 with its proof; for the row's number Lemma A22 and Lemma N22; T16's Remark N16′")
rep('B-O6', 'part1.md', "*Given: Lemma B22 with its proof.* If", "*Given: Lemma B22 with its proof; for the row's number Lemma A22 and Lemma N22; for the bracket what statement 11 is given.* If")
rep('B-O7', 'part1.md', "2088 given also the sentences of statement 11",
    "2088 given also what statement 11 is given: the at most 8 signings outside N_5 then have sum ±14, so |τ| is 2 or 4 and w ≤ 15, or they are at most 2 with w ≤ 20: at most 120 in the place of 160, and 1968 + 120 = 2088")
rep('B-O8', 'part2.md', "at most 56 (T14's Remark 66 (b′)); 20·120 + 12·56 = 3072. ∎",
    "at most 56 (T14's Remark 66 (b′), read for the fourteen elements X_6 ∪ Y with two elements of Z, a multiset with 3-split (6,6,2) and the classes X_6, Y; its proof uses of the two classes only T14's Lemma S6 for each); 20·120 + 12·56 = 3072. ∎")
rep('B-O9', 'part2.md', "(at v = j_Y the three pairs have equal sums and σ(κ) = 0)",
    "(at v = j_Y the three pairs have equal sums, by (G) and (8.4) for every two of them, as in the proof of T18's Lemma K6, and σ(κ) = 0)")
rep('B-O10', 'part3f.md', "Not met: the 3048 of Lemma A22⁺ (the largest P⁺ in case (C2a): 3000)",
    "Not met: the 3048 of Lemma A22⁺ (the largest P⁺ in case (C2a): 3000 in these runs; 3032 for the first referee's pair of (12), and 3032 in the second referee's runs at its second look, 21947 pairs of case (C2a))")
assert len(done) == 17, done
# ---------- the account of the readings (my own sentences) ----------
rep('R-a', 'part0.md', "**What I changed and added after those reports (part 8; the statements 7 to 16 with their proofs and tests) has been read by nobody.**",
    "**Second looks.** What I changed and added after those reports (part 8; the statements 7 to 16 with their proofs and tests) has been read by the two referees at short second looks, each of the text as it stood then (`result.as-at-second-look.md`); their reports are `../report-referee-r1264a-2.md` and `../report-referee-r1264b-2.md`, and each says in its last section what it did not read. (After the first reports this sentence said that it \"has been read by nobody\".) The first (its own changes and additions; as new: Lemma B22⁺, Remarks B4 and R4, Theorem R1264′ and Remark L as it stands, which rest on what the second referee drew), in its words: \"Nothing fails. My five changes are made; my additions stand as I meant them; what the second referee drew holds when read as new.\" and \"after R1 and R2 it may stand as it is\". The second (its own changes and additions; as new: Remark E1, Lemma A22⁺, Remarks E3, E2, E4 and Theorem R1264′, which rest on what the first referee drew), in its words: \"Nothing fails. I ask for two REQUIRED replacements, both wording on what a statement rests on; no number changes.\" and \"with R1 and R2 made, the text may stand.\" What a referee read \"as new\" it had not drawn itself; what a referee read of its own additions is not an independent reading; the verdicts stand at the statements, in the referees' words. The second looks were short: they read the changes and the additions, not the main proofs again; so each statement of the text as returned has been read in full once, at the first look, by the referee of its part. **The last replacements** after those looks (part 8, its last section) are made: the four required ones and the thirteen offered ones, each word for word. No referee has read the text as it stands after these last replacements, and what I changed now has been read by no referee as made.")
rep('R-b', 'part0.md', "written out, checked line by line and tested by me; read by nobody else):",
    "written out, checked line by line and tested by me; read since at the second looks, each as new by the referee who did not draw it, but Remark H, which only the referee who drew it and I have read; at the second looks this bracket ended \"read by nobody else\"):")
rep('R-c1', 'part1.md', "### Statements added after the two referees' reports (read by nobody as they stand here)",
    "### Statements added after the two referees' reports (read since at the second looks: each by the referee who drew it and, as new, by the other, but Remark H; at the second looks this heading said \"read by nobody as they stand here\")")
rep('R-c2', 'part1.md', "in this form nobody has read them. Theorem R1264 above, with 130880, needs none of them.**",
    "in this form each has been read since, at the second looks, by the referee whose it is (not an independent reading) and, as new, by the other referee; the verdicts stand at each statement below, in their words; Remark H (statement 15) has no verdict of the other referee. (At the second looks this said: \"in this form nobody has read them.\") The second looks were short, and the replacements made after them (part 8, its last section) have been read by no referee as made. Theorem R1264 above, with 130880, needs none of them.**")
SL = {
 '**7. Remark E1 (': "(Second looks. The second referee, as new: \"**Remark E1 (statement 7): holds.** I opened both remarks.\" The first, whose it is: \"**Statement 7 (Remark E1): holds.** Every step is as I meant it, and it is no wider.\", which is not an independent reading. One offered replacement of the second referee is taken, in the proof.)",
 '**8. Lemma A22⁺ (': "(Second looks. The second referee, as new: \"**Lemma A22⁺ (statement 8): holds with a replacement (R1).**\"; the replacement, on the standing of T14's Statement N12⁺, is made in the \"Given\". The first, whose it is: \"**Statement 8 (Lemma A22⁺): holds.** The statement, the proof and (b⁺) are as I meant them. It is wider than my argument by one sentence, the author's own: the bound for P⁺. I checked its two lines of proof and they are right; see O3 for the attribution.\" Its offered replacement on whose that sentence is, and the second referee's offered one in the proof, are taken.)",
 '**9. Remark E3 (': "(Second looks. The second referee, as new: \"**Remark E3 (statement 9): holds.**\", with a recount of its own of the five numbers and of P⁺. The first, whose it is: \"**Statement 9 (Remark E3): holds.**\", which is not an independent reading.)",
 '**10. Remark E2 (': "(Second looks. The second referee, as new: \"**Remark E2 (statement 10): holds.** I checked (1) to (4) line by line against Lemma A22's case list, and the lists by 3-split against T16's Lemma S8 and R866's Lemma L8 as they stand.\" The first, whose it is: \"**Statement 10 (Remark E2): holds.**\", which is not an independent reading.)",
 '**11. Lemma B22⁺ (': "(Second looks. The first referee, as new: \"**Statement 11 (Lemma B22⁺): holds.**\" The second, whose it is: \"**Lemma B22⁺ (statement 11): holds.** Each step is as I meant it, and the statement is no wider than the argument.\", which is not an independent reading. Three offered replacements are taken in the \"Given\": two of the first referee, one of the second.)",
 '**12. Remark B4 (': "(Second looks. The first referee, as new: \"**Statement 12 (Remark B4): holds.** 2360, 2128, 2088 and 130218 recompute.\" The second, whose it is: \"**Remark B4 (statement 12): holds.**\", which is not an independent reading. Its two offered replacements, in the \"Given\" and in the bracket, are taken.)",
 '**13. Remark R4 (': "(Second looks. The first referee, as new: \"**Statement 13 (Remark R4): holds.**\" The second, whose it is: \"**Remark R4 (statement 13): holds with a replacement (R2).**\"; the replacement is made: \"statements of final texts alone\" was wider than what is there.)",
 '**16. Theorem R1264′ (': "(Second looks. Read as new by both referees, each for what rests on the other's additions. The first: \"**Statement 16 (Theorem R1264′): holds, with replacement R2.**\"; the replacement is made in the row of form 1, and its offered one in the row of form 2 is taken. The second: \"**Theorem R1264′ (statement 16): holds.** The five sums and margins are right, each form names what it is given, and the quotations of my verdicts are exact.\")",
 '**6. Remark L (how far': "(Second looks, of the remark as rewritten after the first reports. The first referee, as new: \"**Remark L as it stands: holds.**\", with a count of its own of the multiset on Z_467775 by a third arithmetic. The second, whose multisets these are: \"**Remark L: holds.** The multisets, pieces and credits are as I reported them.\" One offered replacement of the first referee is taken, in (2): a clause of the remark as returned is put back.)",
}
for head, text in SL.items(): insert_before_given('SL ' + head, head, text)
append_to_paragraph('SL 14', '**14. Remark E4 (', "(Second looks. The second referee, as new: \"**Remark E4 (statement 14): holds.** Recounted: 6224.\" The first, whose it is: \"**Statement 14 (Remark E4): holds.**\", which is not an independent reading.)")
append_to_paragraph('SL 15', '**15. Remark H (', "(Second looks. The second referee, whose words these are: \"**Remark H (statement 15): holds.** It is my words verbatim, and nothing is proved.\" The first referee's second look gives no verdict on it: it has been read by the referee who drew it and by me only.)")
rep('R-f', 'part3f.md', "### Tests added after the two referees' reports (mine; read by nobody)",
    "### Tests added after the two referees' reports (mine; at the second looks the first referee read the items (12) and (14) and not (13), and neither referee ran my programs after the reports or checked their outputs: each counted the named multisets and pairs of (12) again with a counter of its own; at the second looks this heading said \"mine; read by nobody\")")
rep('R-g', 'part8.md', "## 8. Changes after the two referees' reports (read by nobody)",
    "## 8. Changes after the two referees' reports (read by the two referees at their second looks, each for its own changes), and the last replacements after those looks (read by no referee as made)")
rep('R-h', 'part6.md', "(nobody has read them as they stand here)",
    "(read since at the second looks, by whom the head of each statement says; at the second looks this bracket said \"nobody has read them as they stand here\")")
for f, s in files.items(): io.open(f, 'w', encoding='utf-8').write(s)
print('replacements made: %d tagged steps; files written: %s' % (len(done), sorted(files)))

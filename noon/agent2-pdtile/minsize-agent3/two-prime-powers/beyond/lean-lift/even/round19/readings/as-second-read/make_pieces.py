"""Section 34: the pieces "Given", "The text", "How it was checked", "Whose it is" and "What a reader should also know",
with every quotation taken by command from the final text, the referees' reports and the author's messages.
Q(source, words) asserts that the words stand in the source (white space and bold marks apart) and gives them back in
quotation marks; a quotation that is not found stops the program.  Numbers of files (hashes, words) are computed here.
Writes given.txt, text.txt, checked.txt, whose.txt, know.txt.   usage: make_pieces.py"""
import hashlib, os, re, subprocess
E = os.path.expanduser('~/lean/lift-check/even/round19/')
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '')
FILES = {'T19': 't19/result.final.md', 'RT': 'report-referee-t19a.md', 'RU': 'report-referee-t19b.md', 'RV': 'report-referee-t19c.md',
         'RT2': 'report-referee-t19a-2.md', 'RU2': 'report-referee-t19b-2.md', 'RV2': 'report-referee-t19c-2.md',
         'A1': 'report-t19-after-referees.md', 'A2': 'report-t19-last-changes.md', 'A3': 'report-t19-one-more.md',
         'S1': 'score-nineteen.md', 'S2': 'score-referees-nineteen.md'}
SRC = {k: norm(open(E + p, encoding='utf-8').read()) for k, p in FILES.items()}
NQ = [0]
def Q(src, words):
    w = norm(words); assert SRC[src].count(w) >= 1, (src, w[:90]); NQ[0] += 1
    return '"' + w + '"'
def sha(p): return hashlib.sha256(open(E + p, 'rb').read()).hexdigest()
def words(p): return len(open(E + p, encoding='utf-8').read().split())
def nrep(k, kind): return len(re.findall(r'\*\*R\d+, %s\*\*' % kind, open(E + FILES[k], encoding='utf-8').read()))
W = {3: 'three', 4: 'four', 5: 'five', 6: 'six', 10: 'ten', 12: 'twelve', 16: 'sixteen', 22: 'twenty-two'}

given = [
"- *The nineteen-element text* (the \"Given\" list of its part 1). From section 17's third text: "
+ Q('T19', "(F1) in both directions, (F2), (F3), the fact that a bad signing of two elements has opposite signs (its §1); Lemma G (§3); Remark 6.1 as it stands")
+ ". From the first text of section 30 (N1): " + Q('T19', "Lemma T (as it stands, for any multiset); Lemma 8, items (8.2) to (8.9)") + " and " + Q('T19', "Lemma N (ten elements: |N′| ≤ 2)")
+ ". From the texts of sections 31 to 33, one or two statements each: " + Q('T19', "T12: (8.11) (eleven elements: |N| ≤ 92); Lemma N12, first sentence (twelve elements: |N′| ≤ 8). T13: Lemma A7 (seven elements: |P5| ≤ 6); Lemma B's last line (thirteen elements: |N| ≤ 330). T14: Lemma N14 (fourteen elements: |N′| ≤ 34). T15: Lemma A9 (nine elements: |P5| ≤ 20); Lemma B15 (fifteen elements: |N| ≤ 1204). T16: Lemma N16 (sixteen elements: |N′| ≤ 136). T17: Lemma A11 (eleven elements: |P5| ≤ 70); Lemma B17 (seventeen elements: |N| ≤ 4448).")
+ " And the values " + Q('T19', "β(2) = 1/2 and β(3), …, β(17)") + ", with their sources named; " + Q('T19', "of the statements themselves I opened only T17's") + ".",
"- *What rests on what*, in the text's words: " + Q('T19', "The setting M (Lemma K, Lemma K′, Propositions M1 and M2, Lemma Z, the last two cases of Theorem 1, Theorem 2) uses ONLY (F1), (F2), (F3) and Lemma G: no number of an earlier text.")
+ " The numbers of the earlier texts enter the crude lemmas, and these, as the third referee had the author say, " + Q('T19', "carry Theorem 1's first three cases, Theorem 2's last sentence, and in Propositions 3 and 3′ that a multiset outside the setting M stays below the value of its modulus; the least that they have to spare there is 48")
+ ". Of those numbers the author says: " + Q('T19', "The crude lemmas rest on quoted numbers of N1 and of T12 to T17 of which I read the statements and not the proofs")
+ ". So the exact description in the setting M uses section 17's third text alone; that no multiset outside that setting has as many bad signings rests on numbers of the first text of section 30 and of the six texts of sections 31 to 33, and on the values up to seventeen elements (for nine to eleven the text names both texts of section 30 as sources).",
]

h_fin, h_ret, h_2nd = sha('t19/result.final.md'), sha('t19/result.as-returned.md'), sha('t19/result.as-at-second-look.md')
assert open(E + 't19/result.final.sha256').read().split()[0] == h_fin
text = ("The author returned it with a first sentence that began " + Q('T19', "It is the full statement, proved on paper with two computed tables and tested") + " and went on: " + Q('T19', "no referee has read it, and one lemma of it (Lemma Z) was wrong in a side clause in my first draft and was corrected after a test of mine found a multiset against it (part 7)") + "."
+ " The final text has %d words; its sha256 begins `%s` (as returned: `%s`; as at the second looks: `%s`)." % (words('t19/result.final.md'), h_fin[:16], h_ret[:16], h_2nd[:16])
+ " Every place changed or added after the referees' first reports is marked where it stands, by the text's own account; the twenty-two replacements after the second looks were made word for word, and some of them carry no mark where they stand (the two cases in the proof of Proposition Z′ and the bound 350 in the proof of Proposition T2′, for instance); the four corrections of the sum are marked; the text's part 8 lists all of these. Its counter (`lib19.py`) counts exactly, by slices; by the text it "
+ Q('T19', "is checked against T17's `lib17.py` on small moduli") + ". The tests are, in its words, " + Q('T19', "random, not exhaustive") + ".")

n_req1 = {'RT': 5, 'RU': 5, 'RV': 6}
for k, n in n_req1.items():
    t = open(E + FILES[k], encoding='utf-8').read(); i = t.index('Required'); j = t.index('\n## ', i + 10) if k != 'RU' else t.index('\n### ', i + 10)
    got = len(re.findall(r'(?m)^\*{0,2}(\d+)\. ', t[i:j])); assert got == n, (k, got)
req2 = {k: nrep(k, 'REQUIRED') for k in ('RT2', 'RU2', 'RV2')}; off2 = {k: nrep(k, 'OFFERED') for k in ('RT2', 'RU2', 'RV2')}
assert sum(req2.values()) == 12 and sum(off2.values()) == 10 and sum(n_req1.values()) == 16
out = subprocess.run(['bash', os.path.expanduser('~/bin/cap2g.sh'), os.path.expanduser('~/welch/.venv/bin/python'), '-B', E + 'mine/check_last.py', E + 't19/result.final.md', E + 't19/result.as-at-second-look.md'] + [E + FILES[k] for k in ('RT2', 'RU2', 'RV2')], capture_output=True, text=True).stdout
assert out.strip().endswith('required replacements not made as given: 0') and out.count('new now: 1') == 22, out[-300:]
checked = (
"*First looks.* RT: " + Q('RT', "I found no gap and no counterexample in this part.") + " " + Q('RT', "No multiset above 65526 was met, and none against Theorem 2.")
+ " RU: " + Q('RU', "I found no gap and no wrong number in my part. My own table for Lemma Z equals the author's in every number, and every clause held on 4655 multisets counted exactly from the definition.")
+ " RV: " + Q('RV', "I found no mathematical gap in my part: every statement holds as written, every number I recomputed agrees, and no exact count broke any clause.")
+ " They required %s, %s and %s changes: credits, wording, definitions, \"Given\" lines, and what the author's tests are said to show. One clause of a numbered statement was false as worded: RT's change 2, " % (W[n_req1['RT']], W[n_req1['RU']], W[n_req1['RV']])
+ Q('RT', "M2 (c) is false as worded for a P that is not admissible") + "; it is stated for admissible P now, and Lemma Z, in RU's words at its second look, " + Q('RU2', "uses (c) for admissible P only")
+ ". The author made all %s changes, wrote the referees' further statements out as statements of their own, and reported: " % W[sum(n_req1.values())] + Q('A1', "no number of a statement as returned changed")
+ ". *Second looks*, at the revised text. RT: " + Q('RT2', "The revised part holds, but three sentences of my own first report, which the author copied word for word, were wrong or too loose and need replacing.")
+ " One of the three was its own example against the clause of M2 (c), which showed nothing (it computed a right one). RU: " + Q('RU2', "Proposition Z′'s proof has a hole in its case split, taken over from my own sketch; it closes with two replacements.")
+ " RV: " + Q('RV2', "My part may stand: every one of my six changes is made, both added remarks are proofs as written, and nothing in my part changed that should not have.")
+ " The three second looks gave %s required replacements (%s, %s and %s) and %s offered ones; the author made all %s, and a program of mine finds each new wording once in the final text (`round19/mine/check_last.py`)." % (W[12], W[req2['RT2']], W[req2['RU2']], W[req2['RV2']], W[10], W[22])
+ " *After the second looks,* when writing this section, I counted the sums of the signs in two of the sets of Theorem 2, the 20 and the 6 that are bad at the products of the levels of 3 and 5 with the level of 11 and with the level of 13, for one kind of multiset (`round19/mine/f13_sums.py`) and found that the statement of the theorem listed, for the six signings bad at the product of the levels of 3, 5 and 13, a sum of ±21 among their sums, which nineteen signs cannot have. The author counted it too and corrected four places: "
+ Q('A3', "No step of the proof of Theorem 2 or of Proposition T2′ uses ±21") + "; " + Q('A3', "The number 6 and every other number stand.")
+ " So a wrong detail in the statement of the main theorem, and in clause (Z13) of Lemma Z, stood in the text as returned and passed the author's tests and, in two looks, the one referee whose part these statements were (RU: its first report has Theorem 2 as holding as written in both directions, the list of sets and divisors included, and says that of the sentences of the theorem's proof its programs asserted only the counts they give); the two other referees were not asked to read Theorem 2 (RT read it once without checking it, RV not at all). *What nobody has read:* the replacements after the second looks, and that correction (the text marks both as read by nobody; the author made them by program and, by its message, spot-checked the replaced places and did not reread the whole text). *Which readings were independent:* a statement that a referee drew and the author wrote out was read at the second look by that same referee, except Proposition T2′ (drawn by RU, read as new by RT for its first part and by exact counts of its own) and the first part of Proposition M3 (drawn by RT and by RU, read by both). What each second look did not read stands, in the referees' words, in the text's part 0; what each first look did not read or check, in section 5 of its report. No referee ran a program of the author's (each counted with a counter of its own), and the numbers quoted from the earlier texts were looked up at their sources, as statements, by a copy of RV."
+ " *Sealed before the round and before the referees* (`round19/expect-nineteen.md` and `expect-referees-nineteen.md`, each with its score; the hashes were on my board before the launches): "
+ "0.55 that the instance " + Q('S1', "comes back claiming a full proof of β(19) = 32763/262144") + " (it did) and 0.1 that it " + Q('S1', "gives a multiset with more than 65526") + " (it did not); for the referees 0.8 to " + Q('S2', "All three report no gap that changes 65526")
+ " (so it came), 0.35 to " + Q('S2', "A numbered statement other than the value needs a change of a number or a condition") + " and 0.3 to " + Q('S2', "Proposition M2 needs a change (a hypothesis, a case, or a step of its proof)")
+ " (both came, against my odds, through the one clause of M2 (c)), and 0.03 to " + Q('S2', "A referee gives a multiset above 65526") + " (none did).")

whose = [
"- *The road.* " + Q('T19', "(the 3-tree first; then the divisors prime to 3 sorted by their largest prime with a live level; the two counting tools; the rows of the other first splits by N1's Lemma T with products of the known values): N1, T13, T15, T17. Lemmas B19, C18, D19, S19 are T17's Lemmas B17, C16, D17, S17 in crude form with the numbers for nineteen"),
"- *My brief's leads*, in the text's list: " + Q('T19', "that the largest count is a best choice among systems that exclude one another; the coincidence 3 + 5 + 11 = 19; \"T17's −3 + 5 + 11 = 13 has its like here\" (it does: condition (viii)); that eighteen elements at divisors prime to 3 need a lemma; that the other first splits can lean on the values up to seventeen; the multiset with 65526 and its count by divisor") + ".",
"- *My text of section 30 and its referee.* By the text's list that text has " + Q('T19', "the events E(T, e) of a set T of compatible primes, their sizes, the four sets of three primes that fit at nineteen, the ceiling 65536 and the two reasons why it fails") + " (the second reason is its referee's); and, in the words of the second referee of the nineteen-element text, which the author took over: " + Q('T19', "Within the kind, the best choice, both forced coincidences and the number 65526 as an upper bound are that referee's, argued there in three lines and read now. New here: the third coincidence (condition (viii)), without which that count is 65524; the list of the systems; a proof that does not rest on section 25's statement; and that no multiset outside the kind has more."),
"- *The exact description.* Its first lemmas are older than the author had said: after RT's report the text says of its Lemma K′ (b) that it " + Q('T19', "is section 25's structure statement (Theorem 1 (c) of `kodd3/s/result.final.md`) for the multiset A") + ", and of Lemma K, in RT's words: " + Q('T19', "(K1), (K2) are N2's Lemma 5 for A; (K3) with (K4) is Lemma P of section 25's first text at the value 0 (S_p ⊂ A) and the lower-levels step of its Theorem 1 (b) (A misses S_p). Added here: the form for the sub-multisets of one B, with the clause that an A which cuts S_p has no signing bad at p^(i_p)·d′.")
+ " (Two cautions of RT's own second look stand beside these words in the head of the text's Lemma K: N2's Lemma 5 applies to an A that meets S_p, and of the lower-levels step it is the argument that applies, not its statement.) Of Proposition M1 the same list says: " + Q('T19', "Proposition M1 is section 25's Theorem 1 for {3, 5, 7} at the value 0, counted by `apart.md`'s point 1, with the numbers for nineteen") + " (`apart.md` is my text of section 30). The author's own, by its list " + Q('T19', "Mine, as far as I know") + ": of Proposition M2, in RT's words, " + Q('T19', "one statement for every structure of q (several T-pieces, U-pieces, any level), every pair, both directions, with further primes ≥ 11 below q in the divisor")
+ "; " + Q('T19', "Lemma Z as a computed table over all structures and placements") + " (RU: " + Q('T19', "Whether Lemma Z has a forerunner outside T17 I cannot say") + "); " + Q('T19', "Theorem 1 for all multisets; Theorem 2 with condition (viii) and with \"no condition at 19\"") + "; and " + Q('T19', "of Proposition 3 the three numbers and their proof from Lemma Z; the proposition itself is T17's Proposition 8") + ".",
"- *The referees'.* " + Q('T19', "The statements added after the reports (Proposition M3, Remark M4, Propositions Z′, T2′ and 3′, Remarks C18′ and L7′) are the referees', each named in its head; mine in them: the writing out, the clause on the two outside elements in Proposition T2′, the count of the cases in Remark C18′ (a), and the tests.")
+ " One lemma that the author had called its own is a thirteen-element lemma again: " + Q('T19', "NOT Lemma L7, which is T13's Lemma F (Fc) for q = 7 and nineteen elements") + ".",
"- *Mine:* the brief with its leads (unchecked there), the picture's multiset as the candidate (from the search of my text of section 30) and that it keeps its count modulo 255255; the computations on even moduli and the search told above; the finding of the wrong sum in Theorem 2's statement. Nothing of the proof.",
]

know = (
"Before the referees came, a test of the author's own had found an error of its own: " + Q('T19', "Lemma Z as I first wrote it claimed |Z_11| ≤ 272 in the setting M whether S_3, S_5, S_7 are pairwise disjoint or not") + "; a run " + Q('T19', "stopped at a multiset on Z_56411355 with |Z_11| = 278")
+ ", and " + Q('T19', "The main case (pairwise disjoint) was not touched.") + " The text names what it is least sure of in an order for a referee (its part 6: first the step of Proposition M2 that leads from a divisor with a further factor to the divisor without it; then Lemma Z, which "
+ Q('T19', "has already been wrong once") + "). The revision after the reports was a second sitting, by the text from 01:13 to 01:36 UTC on 30 November. The bounds outside the setting M are crude and are not claimed to be attained. And, as said above: the added statements were read by the referees who drew them, two of them also by another referee; the last replacements and the correction of the sum were read by nobody (the author made them and, by its message, spot-checked the replaced places); no person has read any of it.")

for name, t in (('given.txt', '\n'.join(given)), ('text.txt', text), ('checked.txt', checked), ('whose.txt', '\n'.join(whose)), ('know.txt', know)):
    open(name, 'w', encoding='utf-8').write(t + '\n'); print(name, len(t.split()), 'words')
print('quotations taken by command:', NQ[0])

"""N22: the last replacements after the second looks (each old string must stand exactly once), the account of the readings, and the assembling program (LASTEND)."""
def rep(fn, pairs):
    s = open(fn).read()
    for a, b in pairs:
        if s.count(b) == 1 and (s.count(a) == 0 or a in b): continue
        assert s.count(a) == 1, (fn, a[:70], s.count(a))
        s = s.replace(a, b)
    open(fn, 'w').write(s)
rep('part1.md', [
 ("Lemma G (i), (iii).* Let B be one full group at the first live level l of 7",
  "Lemma G (i), (iii); for consequence (iii) also Lemma C22 (5) (the 7692 of (6,4,4,4,4) is exact) and Lemma N22 (b), (c), (d), none of which uses this proposition.* Let B be one full group at the first live level l of 7"),
 ("|N′(B)| is 7692 + |A(B)|: one of 8206", "|N′(B)| is at most 7692 + |A(B)| (Lemma N22 (d)), and it is 7692 + |A(B)|, one of 8206"),
 ("(Crude: I do not claim that 3466 or 1458 is attained.)",
  "(Crude for 3466: I do not claim that it is attained. 1458 is attained: the twenty-two elements of O23's Remark R7 on Z_35, classes (4,3^6) modulo 7 and (18,1^4) modulo 5, have 1458 signings outside sum 0 bad at 35, by O23's count and by my referee's at its second look.)"),
 ('My referee: "Tables agree', 'My referee: "**Tables** agree'),
 ("O23's case (O2) with Lemma N22 for its X: 904946 + 8206 = 913152.",
  "O23's case (O2) with Lemma N22 for its X: 904946 + 8206 = 913152. (Since the revisions of those two texts, by my referee's second look and not read by me: O23's Proposition R2 has 904914 for 904946, so 913120 here; its Proposition R4 has 19066 for the 23504 of (1); its Lemma E23 has 5400 for the 5434 of (3); T23's Proposition C22′ has 4376 for the 5400 of (3) and 944 for the 1968 of (4). Each is still above mine: 8206, 3898, 514.)"),
 ("asserted by a program of mine (part 3 (7)); read by nobody else.**",
  "asserted by a program of mine (part 3 (7)); read since, as new, by O23's referee at its second look, with three copies of itself (\"Proposition O6 of N22 holds on paper and against both counters\"; \"No gap. The three filled-in steps are right\"), and, as written out, by my referee, whose argument it is (\"The three filled steps are as I meant them, and each is right.\"), which is not an independent reading (at the second looks this head ended \"read by nobody else\"); its \"Given\" and one sentence of (iii) were replaced after those looks (part 8) and have been read by no referee as made.**"),
 ("and no statement of mine leans on them); read by nobody.**",
  "and no statement of mine leans on them); read since by my referee at its second look (\"N22's Remark F, reading aid and by-products: hold as said, for the texts as returned.\", in bold in its report; at the second looks this head ended \"read by nobody\"); two places were replaced after that look (part 8) and have been read by no referee as made.**"),
])
rep('part2b.md', [
 ("By the proof of Lemma A22 (\"The sum\"): A_17(B) = ∅ for the five lists",
  "By the proof of Lemma A22 (\"The sum\"; and, for \"then it is the set of the two signings\", the proof of (A11) and the paragraph \"Exactly 514\", whose arguments for (α) and (β) do not use the list of 7): A_17(B) = ∅ for the five lists"),
 ("which hold the twelve elements of the pairs and none of K",
  "which hold elements of the pairs only (none of K; at most twelve elements between them, so at most eight each)"),
 ("written out and checked line by line by me; read by nobody else)",
  "written out and checked line by line by me; read since at the second looks, by O23's referee as new and by my referee as its own argument written out; at the second looks this head ended \"read by nobody else\")"),
])
rep('part0.md', [
 ("has read the text as returned (`result.as-returned.md`), one look; in its words:",
  "has read the text, two looks: the first, in full, at the text as returned (`result.as-returned.md`); the second, a short one, at the text as revised after its report (`result.as-at-second-look.md`): the changes and the additions, not the main proofs again. (At the second looks this read \"one look\".) **First look**, in its words:"),
 ("**What I changed and added after that report (part 8) has been read by nobody**: above all Proposition O6, which is the referee's own argument (\"my own argument, read by nobody\"), written out and checked by me, and Remark F.",
  "**Second looks.** What I changed and added after that report (part 8) has been read since by my referee at its second look (`../report-referee-n22-2.md`), in its words: \"Everything holds; one small replacement is required, in Proposition O6 (iii), where one sentence is wider than its proof.\" and \"**The text may stand after the one required replacement, and Proposition O6, Proposition C22′ and Proposition R4 may stand as they are.**\" (Proposition C22′ and Proposition R4 are statements of T23 and of O23 as revised after the first reports.) It read its own changes; it read Proposition O6 as I wrote it out (\"The three filled steps are as I meant them, and each is right.\"), which is not an independent reading, the argument being its own; and it read Remark F, the reading aid and the by-products (\"**N22's Remark F, reading aid and by-products: hold as said, for the texts as returned.**\"). **Proposition O6 was read as new by O23's referee at its second look, with three copies of itself** (`../report-referee-o23-2.md`): \"Proposition O6 of N22 holds on paper and against both counters\". The second looks were short: the main proofs were not read again, so the statements as returned have been read in full once, at the first look. (At the second looks this place said that what I changed and added \"has been read by nobody\".) The two reports required two replacements and offered seven; what I did with each is the last list of part 8. **The last replacements, made after the second looks, have been read by no referee as made.**"),
 ("No fresh instance has read what was added after the report. Written, searched and tested", "No referee has read the text as it stands after the last replacements. Written, searched and tested"),
 ("and REVEND UTC (by command).", "and 19:03 UTC (by command); the last replacements after the second looks were made at LASTEND UTC (by command)."),
])
rep('part4.md', [
 ("and no fresh instance has read any of this)", "and, as returned, \"no fresh instance has read any of this\"; for the readings since, part 0)"),
 ("The two multisets with 836928 and 836930 are the coordinator's; the counts of them here are by my program.",
  "The two multisets with 836928 and 836930 are the coordinator's; the counts of them here are by my program.\n- Added after the second looks, a credit that runs toward this text, as that referee's finding and in its words: T23's third referee, at its second look: \"Proposition C22′ (a) is already contained in N22's Lemma F22.\" (Proposition C22′ is a statement of T23 as revised after the first reports; I have not read it.)"),
 ("written out by me; read by nobody):**", "written out by me; read since as new by O23's referee at its second look: part 0):**"),
 ("## 8. Changes after the referee's report (read by nobody)", "## 8. Changes after the referee's report (read since at the second looks: by my referee, and Proposition O6 as new by O23's referee: part 0), and the last replacements after the second looks (read by no referee as made)"),
])
s = open('part4.md').read()
if 'The replacements of the second looks' not in s: open('part4.md', 'w').write(s.rstrip('\n') + '\n' + open('add_part8b.md').read().rstrip('\n') + '\n')
a = open('assemble.py').read()
x = "text.count('TIMEEND') == 0 and text.count('REVEND') == 1"
y = "text.count('TIMEEND') == 0 and text.count('REVEND') == 0 and text.count('LASTEND') == 1"
x2 = "text = text.replace('REVEND', time.strftime('%H:%M', time.gmtime()))"
y2 = "text = text.replace('LASTEND', time.strftime('%H:%M', time.gmtime()))          # after the second looks: the times of the earlier versions stand in part 0"
if y not in a:
    assert a.count(x) == 1 and a.count(x2) == 1; open('assemble.py', 'w').write(a.replace(x, y).replace(x2, y2))
print('last: replacements made')

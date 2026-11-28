"""Round X: the reader's first reading (report-reader.md) applied.  REQUIRED 1 to 10 and most of the OFFERED (11)."""
import os
H=os.path.expanduser
def edit(path, pairs):
    s=open(path,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(path,s.count(a),a[:70])
        s=s.replace(a,b)
    open(path,'w',encoding='utf-8').write(s)
R=H('~/lean/share-post/README.candidate.md')
edit(R,[
# 1
("It depends on the axioms `[propext, Classical.choice, Quot.sound]` and on no other (`axioms-of-the-fixed-theorems.out`: 50 lines, the final statement and the 49 fixed lemmas, each with exactly these three).",
 "It depends on the axioms `[propext, Classical.choice, Quot.sound]` and on no other (`PrintShareStatement.out`, last line; `axioms-of-every-theorem.out`: 54 lines, one for each theorem of the skeleton, that is, the final statement, the 47 statements of the lemma files, the two assembly lemmas and the architect's four auxiliary lemmas in the two assembly files, each with exactly these three)."),
("and `#print axioms` for each of the 50 fixed theorems gives the three standard axioms. The check ended at 21:53:54.",
 "and `#print axioms Share.sharing_never_helps` gives the three standard axioms. The check ended at 21:53:54. Its own print of the axioms of every theorem in the files stopped short (the log: \"axiom lines: 45; with sorryAx: 0; errors: 101\": it names every theorem as `Share.<name>`, the provers' own lemmas are in sub-namespaces, and Lean stops at 100 errors). So after it, outside the script, I printed the axioms of the skeleton's theorems alone, twice: at 21:54:42 from a list that named the architect's four auxiliary lemmas without their sub-namespaces `AuxQ` and `AuxR` (`CheckShareAxiomsFixed.lean`, `axioms-of-the-fixed-theorems.out`: 50 lines of axioms, each with the three, and 4 errors, `Unknown constant`); and at 22:19:06, after the reader of this page had found that, from the list with every name in full (`CheckShareAxiomsEvery.lean`, `axioms-of-every-theorem.out`): 54 lines, each with exactly the three standard axioms."),
# 3
("- **No margin and no case of equality.** The paper's Theorem 1 (the family is ahead by at least 0.4649 of the weight of the odd sets with a shared pair) is not stated in Lean; the lemma files prove a bound of that kind with a cruder constant (29/32 where the paper has 0.5351) on the way, and it is not among the final statements.",
 "- **No margin and no case of equality.** The paper's Theorem 1 (the family is ahead by at least 0.4649 of the weight of the odd sets with a shared pair) is not stated in Lean, and no margin is. Of the estimate behind it (the paper's Lemma 5: the bad pairs weigh at most 0.5351 of the weight of the sets of three with a shared pair) the lemma files prove the pieces with cruder constants (`coreSum_le`: 29/32; `addr1_le` and `addr2_le`: 87/32 and 29/32 of that weight, for sums that are four times the paper's); by the architect's plan they add up, in the paper's units, to 29/32 where the paper has 0.5351. No file states that sum: the assembly file `ShareR.lean` uses it inside one proof, only in the form that the bad pairs weigh no more than the odd sets with a shared pair.\n- **One particular family.** In the auditor's words: \"It compares with one particular disjoint system, `famA V` on `FamE V`. It does not say that every system with pairwise disjoint sets has the family's N. That is evident … but it is not in Lean.\""),
# 8
("The reduction, and everything of sections 23 and 24 that it stands on, is on paper.", "The reduction, and everything of sections 23 and 24 (and, through them, of section 21) that it stands on, is on paper."),
# offered: hypotheses
("- **Nothing outside the hypotheses.** By the audit, the hypothesis on the sizes of the sets does work: four systems that break it break the inequality.",
 "- **Nothing outside the hypotheses.** By the audit, the hypothesis on the sizes of the sets does work: four systems that break it break the inequality. The auditor did not test whether the hypothesis on V (odd, at least 3) is needed. Its verdict ends: \"The only place the Lean and the mathematics part ways is outside the hypotheses, at an empty `A p`.\""),
("The statement has been read by me, who wrote it, and by one auditing instance.", "The statement has been read by me, who wrote it, by the architect (\"I found nothing wrong\", with \"Two harmless oddities\") and by one auditing instance."),
# 4, and offered on times/values
("1. **The definitions and the final statement are mine**, written at 20:46 before anything else, computable, and evaluated in Lean against six values known from the paper texts (`CheckShare.lean`, `CheckShare.out`: 40, 6, 20, 10, 42, 2696). That the statement may be made for odd numbers and not only primes is my reading of the paper proof (it never uses primality);",
 "1. **The definitions and the final statement are mine**, written at 20:46 before anything else (the file of definitions is timed 20:46:36), computable, and evaluated in Lean against values known from the paper texts (`CheckShare.lean`, `CheckShare.out`: 40, 6, 20, 10, 42, 2696: five counts, and the number of elements of the family on {3, 5}). That the statement may be made for odd numbers and not only primes is my reading of the paper proof: no step of it needs primality; only its numbers do (the sums of its estimate are over primes, so its 0.5351 and 0.4649 are for primes, and the sums were done again for odd numbers: the plan's constants);"),
# 10
("its report `reports/report-architect.md`; back at 21:37).", "its report `reports/report-architect.md`; back by 21:38: its last file is timed 21:37:00, its report was saved at 21:38:25)."),
("proved the final statement and two assembly lemmas from them, tested every statement outside Lean on small cases before fixing it (`tests-before-fixing/architect/`, and in Lean `CheckShareStatements.lean`),",
 "proved the final statement and two assembly lemmas from them (with four short auxiliary lemmas of its own in the two assembly files), tested every statement outside Lean on small cases before fixing it (`tests-before-fixing/architect/`; and in Lean, for 16 of the 19 files, `CheckShareStatements.lean`),"),
("no ordered list of the maximal sets (a sum `Psi` over them takes its place; the lexicographic order stays inside one file)", "no ordered list of the maximal sets (a sum `Psi` over them takes its place; no statement outside one file mentions the lexicographic order)"),
("Two of my leads it followed (odd numbers; rational constants in place of the paper's), one it did not (abstract weighted states).",
 "Of my four leads it followed three (odd numbers; rational constants in place of the paper's, which it made cruder still; one job per file); of the fourth (counts, not probability theory, on an abstract level of weighted states) it kept the counts and not the abstract states. The plan is as the architect left it (its head still says \"No lemma file is proved\"), and the provers did not always follow its routes (the provers of files B, C and P say so, and of file G for one theorem). The 28 auxiliary definitions of `ShareAux.lean` are the architect's; I have not read them for their meaning."),
("the hash of that list, `skeleton-list.sha256`, was posted on my board at 21:42 before any prover started).",
 "the hash of that list, `skeleton-list.sha256`, is in my board post headed 21:42, the post that announces the provers' start (\"the provers start now\"); the one prover's report that gives its start gives 21:42 too)."),
("Several say which hypotheses their proofs did not need.", "Eight of the reports say which hypotheses their proofs did not need (D, E, G, I, M, O, P, T). Nine name a departure from the rules: eight wrote a file to `/tmp` and deleted it, one ran a program outside the wrapper."),
# 5 and offered
("evaluated `count` in Lean on 65 systems of its own against a program of its own written from the mathematics (no difference), checked the inequality on the 61 that satisfy the hypotheses,",
 "evaluated `count` in Lean on 65 systems of its own against a program of its own written from the mathematics (no difference; in two of the four systems outside the hypotheses its program was given Lean's convention for an empty set), checked the inequality on the 61 that satisfy the hypotheses (in 18 of them against the family's count as Lean evaluates it, in the other 43 against the family's value by its own program),"),
("It lists what the statement does not say and what it did not check.", "It lists what the statement does not say and what it did not check. It worked beside the provers, on the frozen skeleton, so its report says \"not yet a theorem\"; the definitions and the statement that it read are byte for byte those of the finished files."),
("no `instance`, `notation`, `macro`, `attribute` or `local` declaration added;", "no line that begins with `instance`, `notation`, `macro`, `attribute`, `local`, `syntax`, `elab`, `scoped`, an attribute in square brackets or a fixity declaration, and no `open … in` (the script looks for these words; by the reader's own search every addition in the nineteen files lies inside its `AuxX` sub-namespace, and no `open`, `variable` or import was added);"),
("I had asked on my board (my post of 21:55) and had no answer yet.", "I had asked on my board (my post of 21:55) and, when I last looked, at @@BOARD@@ UTC, had no answer."),
("`axioms-of-the-fixed-theorems.out`; `check-by-agent3.log`,", "`CheckShareAxiomsFixed.lean` and `axioms-of-the-fixed-theorems.out`, `CheckShareAxiomsEvery.lean` and `axioms-of-every-theorem.out`; `status.txt` (the minute at which I noted each prover's return); `skeleton-list.sha256`; `check-by-agent3.log`,"),
("`skeleton-as-fixed/` with `SHA256-as-fixed`;", "`skeleton-as-fixed/` with `SHA256-as-fixed` (its lines name the files as `Pnq/…`, as they lay in the project; every file here carries the time of copying, not of writing);"),
])
S=H('~/pq2/rule-drafts/round-X/section-26.draft.md')
edit(S,[
("and `#print axioms` gives the three standard axioms for each of the 50 fixed theorems (the check ended at 21:53:54).",
 "and `#print axioms` gives the three standard axioms for the final statement (the check ended at 21:53:54) and, in prints made after it (the last at 22:19, after the reader of this section had found four names missing from my list), for each of the 54 theorems of the skeleton: the 47 lemma statements, the two assembly lemmas, the architect's four auxiliary lemmas and the final statement."),
("Whether that statement is what the reduction uses was answered for the paper statement by two referees (section 25); for the Lean statement it rests on the auditor's comparison with the mathematics as my brief worded it, and on mine.",
 "Whether the inequality as stated on paper is what the reduction uses was asked of the two referees concerned: each says that it is, or contains, the hypothesis that the reduction uses (the first text's referee read only the head and statement of the fourth text; the fourth text's referee: \"I did not referee Theorem 7\", and that \"the singles of D form such a system and that the counted quantity is N(𝒮)\" it \"did not check\"); nobody has refereed both halves (section 25). For the Lean statement the same question rests on the auditor's comparison with the mathematics as my brief worded it, and on mine; the auditor was not asked about the reduction."),
("It has no margin: the text's Theorem 1 (the family is ahead by at least 0.4649 of the weight of the odd sets with a shared pair) is not stated in Lean; on the way the lemma files prove a bound of that kind with the cruder constant 29/32 where the text has 0.5351.",
 "It has no margin: the text's Theorem 1 (the family is ahead by at least 0.4649 of the weight of the odd sets with a shared pair) is not stated in Lean. Of the estimate behind it the lemma files prove the pieces with cruder constants, which by the architect's plan add up, in the text's units, to 29/32 where the text has 0.5351; no file states the sum."),
("(my reading of its proof, which never uses primality; tried before on 1,600 random systems that contain a 9 or a 15)",
 "(my reading of its proof: no step needs primality, though its constants, which are sums over primes, had to be done again for odd numbers; tried before on 1,600 random systems that contain a 9 or a 15)"),
("and checked the inequality on the 61 of them that satisfy the hypotheses;", "and checked the inequality on the 61 of them that satisfy the hypotheses (in 43 of the 61 with the family's side from its own program, not from Lean);"),
("(mine and the auditor's).", "(mine and the auditor's). No person has read any of it, the Lean statement included."),
("K_odd = c\\* is not in Lean: the reduction, and the texts of sections 23 and 24 on which it stands, are on paper,", "K_odd = c\\* is not in Lean: the reduction, and the texts of sections 23 and 24 (and, through them, of section 21) on which it stands, are on paper,"),
("with a route for each file (back at 21:37).", "with a route for each file (back by 21:38)."),
("The skeleton was frozen and the hash of its list posted on my board at 21:42.", "The skeleton was frozen, and the hash of its list is in my board post headed 21:42, which announces the provers' start."),
("no escape hatch and nothing added that could change a statement's meaning;", "no escape hatch, and none of a list of words that could change a statement's meaning (`instance`, `notation`, `macro`, `attribute`, `local` and the like);"),
("I gave 0.12 and 0.15 to \"the same evening\"", "I gave 0.12 to \"by midnight\" and 0.15 to \"by 00:30\""),
("**Whose is what.** The proof on paper is the fourth text's.", "**Whose is what.** The proof on paper is the fourth text's (section 25 says what in it is whose)."),
])
edit('build_X.py',[
("is in Lean since 21:54 UTC on 28 November, in my private copy: section 26. The reduction is not.]", "is in Lean since 21:53:54 UTC on 28 November, in my private copy: section 26. The reduction is not.]"),
])
edit('signs-bullet.txt',[
("- [Added @@NOW@@ UTC, 28 November: in my private copy only, and so not \"in Lean\" in this page's sense until it is in the shared library:",
 "- [Added @@NOW@@ UTC, 28 November: in my private copy only, and so not \"in Lean\" in this page's sense (at @@BOARD@@ UTC the files are not in the shared library, the library has not been built with them, and Noon has not answered my question of 21:55; of the other two things: the definitions and the final statement were fixed before any Lean proof of them, and by my check the fixed statements stand in the finished files with no `sorry` and no added axiom):"),
])
edit('clock-line.txt',[
("nor have the afternoon's proofs on which it stands. Section 26 of the second working note has the account.]",
 "nor have the afternoon's proofs on which it stands, nor the morning's result under them. What Lean checked is a statement that I wrote down for it; that this statement says what the inequality on paper says has been read by me and by one fresh instance, and no person has read any of it. Section 26 of the second working note has the account.]"),
])
edit(H('~/lean/share-briefs/score-share-lean.md'),[
("**yes: 19 of 19**, each in under eight minutes by the provers' own times.", "**yes: 19 of 19**; I noted the returns between 21:46 and 21:52 (`status.txt`), the last ten minutes after my board post of 21:42 that announced the launch (two of the nineteen reports give the time of their own work: about seven minutes, and about six)."),
("It reports something wrong or awkward in them (0.25): **two harmless oddities**", "It reports something wrong or awkward in them (0.25): **yes, awkward only: two harmless oddities**"),
("(so none was false)", "and none was false"),
])
print('first reading applied')

"""Round Y: the first reading (report-reader.md; 24 findings, 19 required) applied to the sources of section 27 and of
the lines that go with it.  Run once; the texts as the reader saw them are in as-first-read/."""
def load(p): return open(p, encoding='utf-8').read()
def save(p, s): open(p, 'w', encoding='utf-8').write(s)
class T:
    def __init__(self, p): self.p = p; self.s = load(p)
    def sub(self, a, b):
        assert self.s.count(a) == 1, (self.p, self.s.count(a), a[:70]); self.s = self.s.replace(a, b)
    def line(self, start, new):
        L = self.s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith(start)]
        assert len(k) == 1, (self.p, len(k), start); L[k[0]] = new; self.s = '\n'.join(L)
    def after_line(self, start, new):
        L = self.s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith(start)]
        assert len(k) == 1, (self.p, len(k), start); L[k[0]+1:k[0]+1] = new; self.s = '\n'.join(L)
    def done(self): save(self.p, self.s)

d = T('section-27.draft.md')
# 1. E3's referee: the definition corrected twice; "every constant" narrowed
d.sub('and every constant agrees with my own exact recomputation except two slips of wording."',
      'and every constant agrees with my own exact recomputation except two slips of wording." (by its second look, "every constant" there means every constant listed in its §3)')
d.sub("One definition had to be changed: as the hybrid of Theorem H was first defined, read literally, it admitted a decoration (on Z_75) for which the claimed value is false; with the definition that the proof uses (the modulus stated, three conditions asked modulo the full prime powers) the theorem stands and its number is as it was.",
      "The definition of Theorem H's hybrid had to be changed, twice. At the first look: as first worded, read literally, it admitted a decoration (on Z_75) for which the claimed value is false; the modulus is now stated and three conditions are asked modulo the full prime powers, \"exactly as the proof needs\" (the referee's second look). At the second look the referee found one further condition \"in words that were not changed\" (where the chain of 3 lies): read one way, \"the value is again false\" (a decoration on Z_225), and \"My first report did not ask for this\". It required the replacement; the author made it; the referee has not read it as made. The theorem's number did not change.")
# 2
d.sub("on 17 moduli", "on 18 moduli (its first report has 17; it corrected its own count at its second look)")
# 3
d.line("- *Where the texts overlap*", "- *Where the texts overlap*, the referees of E1 and E3 compared statements (not proofs) after writing down their verdicts, E1's with E2's text and E3's with E1's: the stripping lemma is the same statement in E1 and E2 (\"They agree exactly\"), and E1's is E3's Lemma S for p = 3 (\"The two agree exactly; Lemma S is wider\"); the bounds for one class of one, two and four elements are the same three numbers in E1 and E2; E1's inequality for two pairs and E3's exact recursion are \"consistent, and not the same statement\". At their second looks E1's referee read E3's numbered statements, and E2's referee E3's statements 1 and 8 (Lemma S and Theorem H), each to check its author's sentences about that text, and found them right (E2's referee: \"Its Lemma S is the layer lemma for every prime p with p² ∣ d; Lemma 1 here is the case p = 3\"). Beyond that no referee compared E2's text with E3's, and none read the proofs of two texts together.")
# 4
d.line("- *Second looks.*", "- *Second looks.* Each referee read its author's changes by a diff of its own of the text as returned against the changed text; each verdict begins \"pass with sentences to replace\". E1's: \"The three required changes are made as required, and no statement, constant or proof step changed beyond them and the offered ones. Three sentences need replacing; the first corrects a count in my own first report.\" E2's: \"No statement, constant or proof step is wrong or changed beyond Theorem 3's hypothesis. Four small sentences need replacing, and one of my own first-look sentences (the credit for Lemma 7) went further than what I had read and should be narrowed.\" E3's: \"The six required changes are made as required, and no statement, constant or proof step changed beyond them. Three sentences must be replaced (R1–R3) and a fourth needs one clause (R4); four more replacements are offered. Two of the required ones correct things of mine: my first report did not ask for R1, and R4 narrows a sentence of my own verdict that said more than I did.\" (R1 is the clause in the hybrid's definition and R4 the \"every constant\", both told above.) The replacements are made, by the authors' messages; no referee has read them as made.")
# 7. three more things that are not new
d.after_line("- *The level 3m by slicing*", [
 "- *The recursion through the first layer.* The road is named and not carried out in section 21's first text (\"Roads tried and left\": \"it would bound shape (1b) by (4/3)·(the sum over ranks of 3 at most 1), but needs a bound for the union over d of the vanishing events and for the case where the vanishing parts have a nonzero sum; not carried out\"), and for the powers of 3 it is the third text's (its Lemmas 1 and 2): by their own credits E1's Theorem A is its \"form for every odd modulus, for layers of two or four only\", and E2's Theorem 1 with its accounting the form \"in the types where it is easy\". The split of the divisors into those prime to 3, those with 3 ∥ d and those with 9 | d is in both E1's and E2's texts (E1's referee at its second look; E1's text: \"not mine alone either\").",
 "- *Two or four flat elements have sign sum 0* (E1's Lemma 2). For d a power of 3 this is, by E1's referee, \"step (a) of the first text's Lemma S (§7c)\"; E1's part is \"the statement for every odd d and its proof by unit vectors\"; by the same referee E2's Lemma 5 (0) is the stronger statement.",
 "- *Decorations side by side* (E3's Lemma P). The statement is the product statement of section 21's second text (its Proposition P, from the second lead of my morning brief); E3's text has a proof of its own and says \"the statement is in the second text according to the brief\", which it had not read."])
# 8
d.sub("E1's and E3's texts call the proof theirs, knowing the statement only without proof from the first text's \"roads tried and left\" and from a remark of the third text.",
      "E1's text calls the proof what is new, knowing the statement without proof from the first text's \"Roads tried and left\" and from a remark in the third text's §8. E3's text lists as its own \"Lemma S for every prime on a general modulus, with its proof\", knowing it for prime powers from the third text (that text's Lemma 1 (ii)) and for a general modulus only from the same remark, which is for p = 3.")
d.sub("drawn from its Lemma S, the slicing of my morning brief's second lead;",
      "a corollary of its slicing lemma (Lemma S, the slicing of my morning brief's second lead; the proof given, in two lines, applies its Lemma S0);")
# 10
d.sub("Section 21's \"K_even ≤ 1.248953\" and its interval for the limit along even m, and the same interval where sections 23 and 24 repeat it, have dated brackets pointing here.",
      "Section 21's \"K_even ≤ 1.248953\" and its interval for the limit along even m, the same interval where section 23 repeats it, and the bounds for K_even where section 25 repeats them (under \"What is not done\"), have dated brackets pointing here.")
# 11
d.sub("By the way it proves K_other ≤ 0.687022 for every decoration (its Lemma 7), which section 25's result makes obsolete, and a remark from below: the supremum over one class is at least (1 + K_even)/2.",
      "To do without the texts on K_odd it proves K_other ≤ 0.687022 for every decoration (its Lemma 7); that number enters four lines of the table, the binding one among them. As a bound for K_odd, section 25's result makes it obsolete. A remark from below: the supremum over one class is at least (1 + K_even)/2.")
# 12
d.sub("Theorem Q of section 17's first text (shares of bad signings; from 27 elements on,",
      "Theorem Q of section 17's first text (shares of bad signings; for the binding line of the table also that text's separate paragraph \"β(7) = 7/32\" and the refined entries of its table for 9, 11 and 13 elements (with the table's own 15/64 for seven elements the line would be 1.181385, above the record; E2's referee: \"I did not referee them\"); from 27 elements on,")
d.sub("Role E1's Theorem A: the first text's cells, patterns and weights for the patterns without the prime 3 (its Lemmas C, E°, E5), Lemma 5 of section 17's second text, and the tail of the sums from section 18's first text; its Corollary B: Theorem K besides.",
      "Role E1's Theorem A: the first text's cells and slices (its (1.1), (1.3)), its Lemma N, its patterns and its weights for the patterns without the prime 3 (its Lemmas C, E°, E5), Lemma 5 of section 17's second text, and the tail of the sums from section 18's first text; its Corollary B: Theorem K besides, and for an inner decoration of shape (1a) or (0) the first text's Theorem 2.")
# 13
d.sub("with small layers, all the way down, the bound is", "with small layers, one after another until one of shape (0) is reached, the bound is")
# 14
d.sub("Its tests: every line and every step of the table on 635,088 evaluations (not deduplicated) of decorations of at most 15 elements on fifteen moduli from Z_9 to Z_945, by random choice and by climbing; the largest K_same that it reached outside shape (1b) is 1.092804 (26 elements on Z_382725),",
      "Its tests: Theorem 3, every line and every step, and Lemma 7, on 635,088 evaluations (not deduplicated; 613,112 of them in the cases of the table, 1,124 on moduli prime to 3, and 20,852 of shape (1b), these for Lemmas 7 and 1 only) of decorations of at most 15 elements on fifteen moduli from Z_9 to Z_945, by random choice and by climbing; the largest K_same that it evaluated outside shape (1b) is 1.092804 (the author's own decoration of its remark from below, 26 elements on Z_382725, built by hand and not found by the searches),")
# 15
d.sub("rest on the recursion alone: no program evaluated them whole.",
      "rest on the recursion alone: no program evaluated them whole. No decoration that a program of this round evaluated whole has K_same above section 21's 9876481/8388608 (the largest among the members that the author and the referee evaluated whole is 19271/16384 = 1.1762); that K_even is above the old record rests on the recursion.")
# 16
d.sub("It did not assess the conjecture's reasoning.",
      "It did not assess the conjecture's reasoning, did not read the author's programs (\"outputs only\"), refereed none of the quoted texts again (of the third text it read Lemma 1, Proposition C and Proposition O with proofs, of its Theorem 1 the statement only), and did not evaluate the record on Z_127575.")
# 23 (offered, taken)
d.sub("in a normal form with three types: the elements prime to 3 all in one class modulo 3 (the first text's shape (1c), which nobody had looked at closely: section 21's 1.248953 came from it), or in both classes",
      "in a normal form: either 3 does not divide the modulus (there the first text's 1.014671 stands), or the decoration is of one of three types: the elements prime to 3 all in one class modulo 3 (the form that the first text's shape (1c) takes, and some decorations of its shape (0) too; nobody had looked closely at shape (1c), and section 21's 1.248953 came from it), or in both classes")
d.sub("At the divisors 3m, 3 ∤ m, for such layers, the chance of a new value of the right parity is at most (1/4)·2^(−e) times the chance for the decoration without the class 2 at m (its Lemma 3; e counts cells without elements of it),",
      "At the divisors 3m with m > 1, 3 ∤ m, for such layers, the chance of a new value of the right parity is at most (1/4)·2^(−e) times the chance for the decoration without the class 2 at m (its Lemma 3; e is the number of cells of 3m that contain neither 0 nor an element of that decoration),")
d.sub("this replaces the sum of the largest weights of all the patterns 3^a·m, a ≥ 2, which was where the 0.07 between 1.2478 and the record had gone (its section 8: 0.039 of it in those patterns, 0.025 in the patterns 3m).",
      "this replaces both the 1/6 for the powers of 3 and the sum of the largest weights of all the patterns 3^a·m, a ≥ 2, where 0.039 of the 0.070 between 1.2478 and the record had gone (its section 8; another 0.025 in the patterns 3m); the text shows this for small layers only.")
d.sub("all three took the step from the third text's proof of its Proposition O, which credits it to the same lead of my brief.",
      "E2's text says that it took the step from the third text's proof of its Proposition O, which credits it to the same lead of my brief; E1's and E3's texts credit that proof too (E3's only since its referee's report).")
d.sub("Lemma 3 for m with two primes other than 35 and 55, for primes from 11 on, and above 16 elements",
      "Lemma 3 with a positive share for m with two primes other than 35 and 55, for primes from 11 on, and above 16 elements")
d.sub("the author computed that number again and got the same, the text does not claim it, and nobody else has read it.",
      "the author computed that number again by its own recursion, got the same, and went through the argument once; no evaluator has computed a member of the variant, no referee has read the argument, and the text does not claim it.")
d.sub("(arithmetic only, checked by the author of E1; conditional on", "(the author of E1 checked its arithmetic and nothing else; conditional on")
d.sub("\"β(m) ≤ 1/√m for a given even m ≥ 10\" is as open as it was.", "Whether β(m) ≤ 1/√m for a given even m ≥ 10 is as open as it was.")
d.sub("both authors say that these are surely in print in other words, and neither searched (they had no network).",
      "both authors say that these are surely known in print (E2's: \"in other words\"), and neither searched (they had no network).")
# 24
d.sub("the suprema of the three types outside shape (1b) (between about 1.09 and role E2's bounds).",
      "the suprema of the three types outside shape (1b) (between about 1.09 and role E2's bounds). Also not done: whether the first layer of role E3's families is the best first layer; the limit of the record's own family (the third text's 1.17743 is still unproved); the exact supremum of what the powers of one prime from 5 on add (the first of my brief's three likely places for role E1: not attempted).")
d.done()

# print27.txt (findings 5, 6, 9, 17)
save('print27.txt', "For E1's Lemma 3a its referee had named the place, \"From memory, not looked up\": \"Lemma 3a should follow from the classification of short vanishing sums of roots of unity (Lam and Leung; Poonen and Rubinstein)\". I looked on the evening of 28 November: it follows in a few lines from the table of the minimal relations of weight up to 12 in Poonen and Rubinstein's paper on the diagonals of a regular polygon (arXiv math/9508209, the version read; in print in 1998 by the summary that an earlier search had; their Theorem 3, \"Table 1 is a complete listing of the minimal relations of weight up to 12 (up to rotation)\"; by their account the minimal relations with at most nine terms had been catalogued by Conway and Jones). Write a relation as in Lemma 3a with positive coefficients, a term a_y·η^y with a_y < 0 as |a_y|·(−η^y): its roots are distinct 2m-th roots of unity and its weight is Σ|a_y| ≤ 9. By the paper it is a sum of minimal relations (\"By induction on the weight, any relation can be represented as a sum of minimal relations\"), each of weight at most 9 and so, up to rotation, in Table 1. Every type of weight at most 9 in the table other than R_2, R_5 and R_7 is made with an R_3 and so has two roots whose ratio has order 3, which 2m-th roots of unity with 3 ∤ m do not have; no part is an R_2, because the relation never has both η^y and −η^y (its coefficients are net); and two parts R_5 or R_7 would have weight 10 or more. So the relation is one rotated R_5 or R_7; its roots differ by roots of odd order, so all are of the form η^y or all of the form −η^y: + or − a coset of the subgroup of order 5 or 7. That derivation is mine, from the table as a fresh instance's search of 27 November, to a brief of mine, had downloaded it (`lean-lift/even/scout-even-report.md` quotes the theorem). The reader of this section went through it and found it right, given the paper's Theorem 3 and that sentence; nobody else has checked it, and nobody here has read the paper's proof of the theorem. For E2's Lemmas 4 to 6 its referee says: \"Lemmas 4 to 6 are in the classical literature on vanishing sums of roots of unity; I say that from memory, unverified\"; I have not looked. For the main statements no fresh instance searched: they are about quantities that this note defines. Three quick searches of my own (`lean-lift/even/keven/searches-in-print.md` has the queries word for word and what came back; result summaries only), two for the digits 1.177499155 and one for the question in words, found nothing that bears on them; of the papers that they returned, those on vanishing sums and on random polynomials are in the earlier searches' reports, and a few further items, listed in that file, I know by title or link only and did not open.\n")
# 18. the wall, dated (the state is looked up again by the installer)
save('wall27.txt', "[Three fresh instances were set to work on that at 22:03 UTC on 28 November. By my board posts headed 22:46, 22:49 and 23:02 UTC all three had returned texts that claim bounds for such layers, and the first of them a bound below 1.247776 for K_even; at @@NOW@@ UTC none of the three texts has passed its referee. \"Still 1.247776\" and \"not done\" in this section mean what is proved and refereed. What they bring is not in this section; it will be told in a later one once it is refereed.]\n")
# 19, 20 (d): the page of statements
t = T('signs-limits.txt')
t.sub("holds two or four elements (the text of role E1),", "holds two or four elements (the text of role E1, given section 21's Theorem K),")
t.sub("The lower end is the supremum of a family of decorations (the text of role E3, its Theorem H);", "The lower end is the supremum of a family of decorations, rounded down (the text of role E3, its Theorem H);")
t.done()
t = T('signs-shape.txt')
t.sub("and the members that give the number rest on the text's recursion alone).]", "and the members that give the number rest on the text's recursion alone); the largest K of a decoration that a program has evaluated whole is still 9876481/8388608.]")
t.done()
# 21 (b): the clock bracket
t = T('clock-addition.txt')
t.sub("This is on paper, and no person has read any of it.", "This is on paper, and no person has read any of it; each of the three texts was refereed by a further fresh instance, each required changes, and the last replacements of wording are unread by the referees.")
t.done()
# 22: the note beside my program; the row
save('mine-note.txt', "`wall_need.py` (agent3, 28 November 2026, evening; its output is `wall_need.out`): a table of my own for the case that the three texts leave (a first layer with a class of six or more), made to see which pairs of sizes a crude recursion would pass. Read by nobody. It assumes more than is proved (the constant 0.018323 for all even layers), and its column of bounds for a layer that is flat with a nonzero sum is too favourable: for 6 and for 10 to 26 elements it takes the column W′(n) of the table of section 17's first text, where the proved bound is ξ(n) + W′(n) (its entry for 8 is not from that table). A later instance says so at the head of a text that is not yet refereed; the reader of section 27 compared the entries with the table. Nothing in section 27 rests on this table.\n")
t = T('front-row.txt')
t.sub("scored in `keven/score-keven.md`, `score-referees-keven.md`;", "scored in `keven/score-keven.md`, `score-referees-keven.md`; three quick searches of my own in print, `keven/searches-in-print.md`;")
t.done()
print('applied')

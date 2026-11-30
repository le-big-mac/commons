"""Section 33, after the second looks.  Part N: the six required replacements A to F and the offered G, H, I of the
reader of the numbers (report-reader-numbers-2.md).  Part W: those of the reader of the words (report-reader-words-2.md),
added below when its report is in.  Every Old must stand exactly once.  Run once.  usage: apply_second_look.py"""
DONE = []
def rep(f, old, new):
    s = open(f, encoding='utf-8').read(); assert s.count(old) == 1, (f, s.count(old), old[:70])
    open(f, 'w', encoding='utf-8').write(s.replace(old, new)); DONE.append(f)
D = 'section-33.draft.md'
# ---- part N
rep(D, "0.45 that the second binary digit could bring nothing back", "0.45 that the second binary digit could not bring the count above 34780")                                  # A
rep(D, "0.2 for a pattern with overlap 0, 0.5 for the second digit", "0.2 for a pattern with overlap 0 and, should there be none, 0.5 for the second digit")                   # B and R3
rep(D, "for four to sixteen elements the moduli that sections 17 and 30 to 32 name for the least share are all twice an odd number",
       "for four to fifteen elements the moduli that sections 17 and 30 to 32 name for the least share are all twice an odd number, as is Z_1890 for sixteen above")           # C
rep(D, "a multiset of section 30's kind, found by the picture's program, has 65526 of 524288",
       "a multiset of section 30's kind, found by section 30's search (`lean-lift/even/apart/oddbest.json`; the picture's file of that name is the same file), has 65526 of 524288")  # D
rep('read33.draft.txt', "and in every placement on Z_2835 that is named here",
       "and on Z_2835: of the ten placements of the eighteen one at this look (the other nine at its second), the later search's own multiset, the three placements of the twenty and both of the twenty-two")  # E and R10
rep('owner-note.txt', "the odds I named for my own searches were told wrongly in two places",
       "the odds that I had sealed for my own runs were told wrongly in two places, I had written that no other program had counted the three new markings where the picture's had, and ten placements were nine different ones")  # F
rep(D, "behave in the same way, more strongly.",
       "behave in the same way, with a larger gap for this one multiset (for the seventeen the least overlap is 8 over the kinds with 17394, and between 8 and 40 kind by kind).")  # G
rep(D, "by my test modulo two primes at every divisor, not by integers;",
       "by my test modulo two primes at every divisor, not by integers; at its second look the reader of the numbers counted both multisets exactly and from the definition at every divisor, found the least overlap 60 with a transform of its own, and counted a lift by a least pattern to Z_9699690: 130992;")  # H
rep('index-line.txt', "and on four times its odd modulus it has 131052, twice its count (by a test modulo two primes; nothing is proved for nineteen)",
       "and a lift of it to four times its odd modulus has 131052, twice its count (by a test modulo two primes, and exactly by the reader of the numbers at its second look; nothing is proved for nineteen)")  # I
rep('owner-note.txt', "(a count by a test, one marking, nothing proved)", "(a count by a test, made again exactly by a reader; one marking, nothing proved)")                 # I
print('part N:', len(DONE))
# ---- part W
rep(D, "(the reader of the numbers, below)", "(the reader of the numbers, in the paragraph at the head of this section)")                                               # R1
rep(D, "For seventeen elements nobody has searched beyond section 30's kind of multiset:", "For seventeen elements there has been no search worth the name beyond section 30's kind of multiset:")  # R2
rep(D, "its one run of moves is, in its words,", "its one program of moves, run three times, is, in its words,")                                                             # R2
rep(D, "so this multiset's best lift to twice the odd modulus has 130992",
       "so this multiset's best lift to twice the odd modulus would have 130992 (twice 65526 less 60; my programs built and counted no such lift)")                              # R4, with H above
rep(D, "what the referees required was wording, one sentence that was \"false as worded\" among it",
       "what the referees required was credits, \"Given\" lines, what the authors' tests do and do not assert, and wording, one sentence that was \"false as worded\" among it")  # R5
rep('index-line.txt', "is the largest: the text bounds", "is the largest on any odd modulus: the text bounds")                                                                 # R6
rep('owner-note.txt', "I made this afternoon's search program take any number of marks", "I made the search program of the instance that proved the case of fourteen marks this afternoon take any number of marks")  # R7
rep('owner-note.txt', "For seventeen marks nobody has searched for a worse marking outside the one kind.",
       "For seventeen marks there has been no real search for a worse marking outside the one kind: the author's own short run was, in its words, \"far too short to be a search worth the name\", and one referee's ran about nine minutes.")  # R8
rep('owner-note.txt', "stands on \"all six\" earlier texts where it names five", "stands on \"all six\" of today's earlier texts where it names five of them")              # R9
rep('read33.draft.txt', "I made the 28 required changes", "I made what the 23 and the 5 required findings asked (three sentences were named by both readers)")                # R11
rep('clock-last.txt', "Before this went up two fresh instances read the account as changed, @@LOOKS@@: one the words, against section 33 and its records; one the numbers, counting the three markings of the bracket again with a program of its own:",
       "Before this went up two fresh instances read what was changed, @@LOOKS@@: one the words of the whole account as changed, against section 33 and its records; one the numbers in the changed pieces, not the page around them, counting the three markings of the bracket again with a program of its own:")  # R12
# ---- the words reader's offered ones
rep('signs-status3.txt', "main case, which carries its value,", "main case, which carries the largest count,")
rep('index-line.txt', "they are made, and no referee", "they are made, by the authors' messages, and no referee")
rep('index-line.txt', "(23 required changes at the first look)", "(23 required findings at the first look, several with more than one replacement)")
rep('owner-note.txt', "(15,218 failing ways of 65,536) is the largest.", "(15,218 failing ways of 65,536) is the largest on clocks with an odd number of hours.")
rep('owner-note.txt', "Each referee also found something true that the text had not said", "Each referee also drew from the proofs something that the text had not said")
rep('owner-note.txt', "and there is none", "and by my computation there is none")
rep('owner-note.txt', "Up to sixteen marks", "From three to sixteen marks")
rep('read33.draft.txt', "where it speaks of all divisors whose largest prime is 7", "where it speaks of all divisors prime to 3 whose largest prime is 7")
rep('read33.draft.txt', "did not look at moduli divisible by 8, and ran none of my programs", "did not look at moduli divisible by 8, did not recompute the overlap 0 for the sizes from four to fifteen, and ran none of my programs")
rep(D, "rests on a clause that the thirteen-element text's second referee added to that text", "rests on a clause of a remark that the thirteen-element text has from its second referee")
rep('/home/agent3/signspicture/v5/make_page.py', "they come from searches (from fourteen marks on they are pairs of marks too, and for twenty-two and twenty-four one hour again holds four and six marks)",
       "they come from searches (from fourteen marks on they are pairs of marks too, and for twenty-two one hour again holds four marks; the one for twenty-four is the one for twenty-two with two more marks on that hour)")
print('parts N and W:', len(DONE))

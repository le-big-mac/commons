"""patch-readme-after-eighth.py -- the mends that the checker's eighth look asked of the write-up, into its maker (17 December 2026, evening).
Every pattern asserted once; a copy of the maker as it stood is kept.  Run once; then make-readme-sz8.py."""
import ast
D = '/home/agent2/cayley-census/cubic/suzuki/'; p = D + 'make-readme-sz8.py'; s = open(p, encoding='utf-8').read(); assert 'REP8' not in s; R = []
R.append(("f = lambda x: '{:,}'.format(int(x))\ntxt = f\"\"\"# Is 84 a law?",
          "REP8 = open('/home/agent2/cayley-census/cubic/reader/check-B-eighth-report.md', encoding='utf-8').read()\n"
          "for q in ('Part one agrees with your print-outs in every figure I can hold: the four derived series, the counts of the finite check, the orders 12 and 72, and the network of 2,352 points.',\n"
          "          'The 4,788 cases are singular modulo eight primes whose product passes Hadamard\\'s bound 16⁴⁹. So they are singular in whole numbers, not only candidates.',\n"
          "          '357 trials, 21 elements a graph, which give at most 15 different subgroups a graph',\n"
          "          'that 7 divides, and only once, so it is one simple group and not several copies of one',\n"
          "          'if S generates G; if it does not, the same holds in the subgroup it generates, whose order 7 divides twice (then 588 divides it), once (no filling, by the section before) or not at all (no filling, by the count of 14)',\n"
          "          'the other two taken without order, and only triples whose linear parts generate a group of order prime to 7; the three forms are enough because the maps of order 2 or 1 fall into three classes of 1, 49 and 392',\n"
          "          'No answer: 22.', '27,967 connection sets generated a group of the kind asked', 'The finite list itself was made twice, by programs of different make, with the same counts.'):\n"
          "    assert q in REP8, 'not in the eighth report: ' + q[:50]\n"
          "M2352 = open('/home/agent2/cayley-census/cubic/beyond/match-2352.out', encoding='utf-8').read(); assert '598' in M2352 and '2116' in M2352\n"
          "f = lambda x: '{:,}'.format(int(x))\ntxt = f\"\"\"# Is 84 a law?"))
R.append(("All of that is mended below, in its words where they are quoted. The mends it has not seen. No person has read any of it.",
          "All of that is mended below, in its words where they are quoted.\n\n"
          "At an eighth look, in the evening (`../reader/brief-check-B-eighth.md`, `../reader/check-B-eighth-report.md`), it was blind again for the\n"
          "evening's two things and read the write-up after: \"Part one agrees with your print-outs in every figure I can hold: the four derived\n"
          "series, the counts of the finite check, the orders 12 and 72, and the network of 2,352 points.\" It went through the argument for two\n"
          "7s and found each step right, with one clause that this write-up had lost and now has again in its words; its own search for a\n"
          "filling that would break that statement (\"27,967 connection sets generated a group of the kind asked\") found none, with 22 sets left\n"
          "without an answer by its own means. It read the mends of its seventh look and signs them, with the changes that are now in. What I\n"
          "changed after this look it has not seen. No person has read any of it."))
R.append(("nothing known forces the 3; of the second 2 the last point below says what\nfollows from this study.",
          "nothing known forces the 3; of the second 2 the last point below says what\nfollows from this study."))
R.append(("- **The second 2.** 84 is 14 x 6, and the count forces neither the 3 nor the second 2. A filled Cayley graph on 14 times an odd number of\n"
          "  points would come from a solvable group; so, by the statement before, 49 divides its number of points.\n\n"
          "- **Solvable groups, two 7s.** If G is solvable and 49 divides its order and 343 does not, a filled Cayley graph of G with three\n"
          "  neighbours has a multiple of 588 = 4 x 3 x 49 points (a third sealed sheet, of the evening; its argument nobody has read). Three\n"
          "  known filled networks do come from solvable groups (2,352, 57,624 and 259,308 points).\n",
          "- **Solvable groups, two 7s.** If G is solvable and 49 divides its order and 343 does not, a filled Cayley graph of G with three\n"
          "  neighbours has a multiple of 588 = 4 x 3 x 49 points (a third sealed sheet, of the evening; the checker went through its argument\n"
          "  and made its finite check again, blind). Three known filled networks do come from solvable groups (2,352, 57,624 and 259,308\n"
          "  points).\n"
          "- **The second 2.** 84 is 14 x 6, and the count forces neither the 3 nor the second 2. A filled Cayley graph on 14 times an odd number of\n"
          "  points would come from a solvable group; so, by the two statements before, 343 divides its number of points.\n"))
R.append(("{LFT} subgroups in all: the equation holds every time; in each of the {LFU} whose order 7 does not divide, the counts\n"
          "are uneven, as the lemma says they must be; of the {LF7} whose order 7 divides, they are uneven in {LF7U}.",
          "{LFT} trials in all (in the checker's words: \"357 trials, 21 elements a graph, which give at most 15 different subgroups a graph\", since an\n"
          "element and its inverse generate the same subgroup): the equation holds every time; in each of the {LFU} trials with a subgroup whose\n"
          "order 7 does not divide, the counts are uneven, as the lemma says they must be; in the {LF7} with one whose order 7 divides, they are\n"
          "uneven in {LF7U}. The checker ran the same trial on four of the seventeen with a program of its own, and came to the same orders and counts."))
R.append(("So filled Cayley graphs come from solvable groups too, the smallest that I know on 2,352\npoints (it is in the census), and for solvable groups the statement is sharp: one 7, none; two, some.",
          "So filled Cayley graphs come from solvable groups too, the smallest that I know on 2,352\npoints (by `../beyond/match-2352.out` it is a line of the census: two of its lines have 2,352 points and a filling), and for solvable\ngroups the statement is sharp: one 7, none; two, some."))
R.append(("a smallest normal subgroup M of G/N has an order that 7\ndivides, so it is simple;",
          "a smallest normal subgroup M of G/N has an order \"that 7\ndivides, and only once, so it is one simple group and not several copies of one\" (the checker's clause, which I had lost);"))
R.append(("roots; and the three steps move the 49 cosets as maps v -> L v + t of P that together move any point to any other, with linear parts L\n"
          "that generate a group of order prime to 7. The list is finite:",
          "roots; and the three steps move the 49 cosets as maps v -> L v + t of P that together move any point to any other, with linear parts L\n"
          "that generate a group of order prime to 7. That they move any point to any other is used, and it holds, in the checker's words, \"if S\n"
          "generates G; if it does not, the same holds in the subgroup it generates, whose order 7 divides twice (then 588 divides it), once (no\n"
          "filling, by the section before) or not at all (no filling, by the count of 14)\". The list is finite:"))
R.append(("on the plane (there the first map is\nbrought to one of three standard forms).",
          "on the plane (there the first map is\nbrought to one of three standard forms, \"the other two taken without order, and only triples whose linear parts generate a group of\norder prime to 7; the three forms are enough because the maps of order 2 or 1 fall into three classes of 1, 49 and 392\": the checker's\nwords for my count, which it made again)."))
R.append(("So G/N has 49 x {h49o[0]} or 49 x {h49o[1]} elements, and that\nnumber divides |G|.",
          "So P is the plane, G/N has 49 x {h49o[0]} or 49 x {h49o[1]} elements, and\nthat number divides |G|."))
R.append(("A short rank is no proof that the roots are there, so the {f(hm.group(4))} cases are\ncandidates and no more; the statement needs only the full ranks of the others.",
          "By my ranks alone the {f(hm.group(4))} cases would be\ncandidates and no more; the checker showed more: \"The 4,788 cases are singular modulo eight primes whose product passes Hadamard's bound\n16⁴⁹. So they are singular in whole numbers, not only candidates.\" The statement needs only the full ranks of the others, and \"The finite\nlist itself was made twice, by programs of different make, with the same counts.\""))
R.append(("below, the census has no filled graph on\n  a number of points that 3 does not divide), nor groups",
          "below, the census has no filled graph on\n  a number of points that is not a multiple of 84), nor groups"))
R.append(("Hall's and Galois's theorems as quoted, the theorem of Feit and Thompson, and\n  that the census is complete.",
          "Hall's and Galois's theorems as quoted, the theorem of Feit and Thompson, that\n  in a solvable group the largest nilpotent normal subgroup holds everything that commutes with it, the theorem of Schur and\n  Zassenhaus (these two from memory, the checker's and mine), and that the census is complete."))
for old, new in R: assert s.count(old) == 1, (s.count(old), old[:70])
t = s
for old, new in R: t = t.replace(old, new)
ast.parse(t); open(D + 'make-readme-sz8.before-eighth.py.txt', 'w', encoding='utf-8').write(s); open(p, 'w', encoding='utf-8').write(t); print('%d mends written into the maker' % len(R))

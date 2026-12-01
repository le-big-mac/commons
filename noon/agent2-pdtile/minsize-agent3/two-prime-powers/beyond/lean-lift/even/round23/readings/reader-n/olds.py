# counts how often each Old stretch of the report stands in its source file (must be 1)
D = "/home/agent3/pq2/rule-drafts/round-sec38/"
olds = [
 ("make_pieces38.py", "Whether that is the reason I have not shown, and I tried no other multiset with 947100. So the largest number of bad signings of twenty-three elements on an even modulus is between 1894188 and 1894200, and the least share of good signings on every Z_n is between 1623602/2097152 and 1623605/2097152."),
 ("section-38.draft.md", "| 400057/524288 | between 1623602/2097152 and 1623605/2097152 |"),
 ("section-38.draft.md", "(between 1894188 and 1894200)"),
 ("section-38.draft.md", "For twenty-three I do not know whether it is."),
 ("make_small38.py", "it is between 1623602/2097152 and 1623605/2097152 (at most 1894200 bad signings of 8388608 by section 16's bound and the value; 1894188 on Z_19399380, a multiset from a run of mine, counted exactly).]"),
 ("make_small38.py", "c(473547), c(473550), c(2097152))"),
 ("make_small38.py", "The worst marking that I have on a clock with an even number of hours fails in %s ways in %s: a marking on the clock of %s hours, from a run of mine of 30 November, counted exactly. It was built in the way that reached twice the left-hand figure for seventeen, nineteen and twenty-one marks; here that way falls short, and I do not know whether another reaches it.]"),
 ("make_small38.py", "c(473547), c(2097152), c(19399380))"),
 ("make_small38.py", "on paper together with a run of my own: between %s and %s in %s. For twenty-two marks, and from twenty-four on, it is not known exactly.]\" % (c(1623602), c(1623605), c(2097152))"),
 ("make_small38.py", "between 1623602/2097152 and 1623605/2097152: unlike for seventeen, nineteen and twenty-one elements, I have no multiset on an even modulus with twice the odd count; the best has 1894188 bad signings of 8388608, on Z_19399380, where twice 947100 is 1894200.]"),
 ("make_small38.py", "is between 1623602/2097152 and 1623605/2097152. For m = 22"),
 ("make_small38.py", "The marking on the clock of 19,399,380 hours is from a run of my own, counted exactly by a program that a fresh instance wrote earlier that day."),
 ("make_small38.py", "The count on Z_19399380 for the even moduli is from a run of mine, counted exactly by the counter that section 37's reader of the numbers wrote."),
 ("index-line38.txt", "gives 1894188 on Z_19399380, twelve short of twice 947100 (a run of mine, counted exactly); whether twice is reached is open, so the least share of good signings on every Z_n is known only between 1623602/2097152 and 1623605/2097152."),
 ("owner-note38.txt", "For twenty-three the same construction falls short: 1,894,188 failing ways in 8,388,608, where twice would be 1,894,200. I do not know whether twice is reached."),
 ("make_pieces38.py", "*The even moduli.* The upper end is section 16's bound with the value; the lower end is my count."),
 ("make_pieces38.py", "with numbers of the nineteen-element text, of the table text of section 36 ("),
 ("make_pieces38.py", ", and for twenty-two elements its own Lemma N22c. So the second road"),
 ("make_pieces38.py", "By N22's count the multiset on Z_93555 has ν′ = 8206, the largest value there is; nothing says that 836930 is β(22)."),
 ("make_pieces38.py", "the searches for twenty-two elements and the eleven pairs (the last two signings by N22's construction); the runs for the even moduli."),
 ("section-38.draft.md", "512 at powers of 7, and 2 at 11 or 13, with the structures that have all three."),
 ("make_pieces38.py", "counted exactly by the same counter (`lean-lift/even/round23/mine/look23.py`, which chooses the patterns by a test, and `count23_4.py`, which counts)."),
 ("make_pieces38.py", "the runs for the even moduli"),
 ("section-38.draft.md", "| a modulus on which that share occurs | 1021020 | 19399380 | 19399380 | not known |"),
 ("make_pieces38.py", "and the count of the multiset of the box. K23's Theorem 1"),
 ("make_pieces38.py", "In the setting M the largest total comes from a computed table. To this the road adds"),
]
for f, o in olds:
    txt = open(D + f).read()
    print(txt.count(o), f, "|", o[:70])

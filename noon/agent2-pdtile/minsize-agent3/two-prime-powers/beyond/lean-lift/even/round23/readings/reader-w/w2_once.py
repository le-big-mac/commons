D = '/home/agent3/pq2/rule-drafts/round-sec38/'
FILES = ['section-38.draft.md', 'make_pieces38.py', 'make_small38.py', 'build_sec38.py', 'index-line38.txt', 'owner-note38.txt', '/home/agent3/signspicture/v10/make_page.py', '/home/agent3/signspicture/v10/picture.html']
T = {f: open(f if f.startswith('/') else D + f, encoding='utf-8').read() for f in FILES}
OLDS = [
 "What the referee added of its own (the reason on the further divisors; the proof for the signings of 17 and 19; the value 8 for the multisets with 947098) nobody has read.",
 "and proved what the reader's report had only computed, that the signings of 17 and of 19 add to X for every pattern.",
 "There was no real search at twenty-three: T23 has ",
 ", and my search program does not fit the memory limit there.",
 "On the clock page three older sentences on the right-hand figures of its table have dated additions,",
 "which two of the authors and three of the referees each computed with a program of their own.",
 "and on an argument of that evening that no clock does worse, which that instance and I found apart and one further instance has read.",
 "That no clock does worse is an argument of the same evening, which that instance and I found apart and one further instance has read;",
 "that none has more is an argument which that instance and I found apart the same evening and which one further instance has read.",
 "by a multiset of the reader of the numbers and an argument that it and I found apart, read by one referee",
 "since then the exact values of sections 30 to 38 for nine to twenty-one and for twenty-three elements have replaced those bounds; of this sentence there remain the even m from 22 to 46.",
 "at the first looks none found a gap, and 39 changes went to the authors as required, none to the bound of a main statement.",
 "at the first looks none found a gap;",
 "None found a gap.",
 "by a multiset that this section's reader of the numbers found and an argument of the same evening, read by one referee.",
 "read by one referee; so the least share of good signings of twenty-three elements, over all Z_n, is 405901/524288.",
 "a bracket in the row of section 36;",
 "The multiset on Z_38798760 with 1894192 and the computation over all placements are this section's reader's of the numbers;",
 "Three quick searches in print of my own found no statement of this kind",
 "For the multiset of the box X is at least 8 for every such pattern",
 "K23's Proposition M2 with the sets that it defines",
 "T23's Theorem 2 could stand for K23's only together with the hypothesis on twenty-two elements.",
 "give the largest count for each set of the primes from 11 to 23,",
 "836,512", "836,930", "by three of the four instances of section 38", "a number about twenty-two marks in section 38",
 "the runs for the even moduli. The one line",
]
for o in OLDS:
    print([T[f].count(o) for f in FILES], '|', o[:90])
print('files:', [f.split('/')[-1] for f in FILES])

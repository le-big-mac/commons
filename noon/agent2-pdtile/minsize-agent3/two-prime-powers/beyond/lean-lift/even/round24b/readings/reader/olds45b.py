import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(n): return open(os.path.join(D, n), encoding='utf-8').read()
S = {'sec': rd('section-45.draft.md'), 'pcs': rd('pieces45.md'), 'idx': rd('index-line45.txt'), 'own': rd('owner-note45.txt')}
OLD = [
 ('sec', "The plan had done this sum with 32256 for |Z(C)|,"),
 ('sec', "In one of the cases the number is a crude sum (16252); both referees, each alone, drew that"),
 ('sec', "|Z(C)| ≤ 32872 always,"),
 ('sec', "These are sums of numbers of the earlier texts on twenty elements, read for the set Z;"),
 ('own', "None found a gap. Two of the three texts say of themselves that they prove less than was asked."),
 ('sec', "Each report says which proofs of the earlier texts its referee read in place; most quoted statements were taken as they stand there."),
 ('idx', "and the number 7714 that the main row needs."),
 ('sec', "The tenth list, (14,2,2,2,2), is by an argument of one referee ("),
 ('sec', "For the six second looks: 9, 2, 0.141;"),
]
for k, o in OLD: print(S[k].count(o), k, o[:80])
# what stands right after two of them, to word the News
i = S['sec'].find("both referees, each alone, drew that"); print(repr(S['sec'][i:i+120]))
i = S['sec'].find("Together they required 46 changes:"); print(repr(S['sec'][i-60:i+60]))
i = S['sec'].find("The tenth list, (14,2,2,2,2), is by an argument of one referee ("); print(repr(S['sec'][i:i+160]))

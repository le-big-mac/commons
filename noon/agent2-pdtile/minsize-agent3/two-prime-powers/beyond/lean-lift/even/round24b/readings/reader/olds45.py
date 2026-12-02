# reader: does each Old stand exactly once in the source file named?
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(n): return open(os.path.join(D, n), encoding='utf-8').read()
S = {'sec': rd('section-45.draft.md'), 'pcs': rd('pieces45.md'), 'idx': rd('index-line45.txt'), 'own': rd('owner-note45.txt')}
OLD = [
 ('sec', "My arithmetic, which nobody has read: for B not heavy the plain sum is 335920 + 4·32872 + 8206 + 17440 = 493054, below 501954, so that case closes once the frame itself is proved for twenty-four elements. For B heavy the same sum would need |N′(B)| ≤ 26340, and the least of section 44's thirteen heavy numbers is 26696: **no heavy list closes by the plain sum as the texts stand.**"),
 ('sec', "With 32872 where the plan had hoped for 32256, the plain sum closes the row only for multisets that are not heavy (my arithmetic, below)."),
 ('idx', "(with 32872 no heavy list closes by the plain sum, by my arithmetic)"),
 ('own', "and with 32,872 the simple sum works only for markings that are not heavy."),
 ('sec', "a number for |Z(C)| below 32872 where the plain sum needs one, or trades list by list;"),
 ('sec', "What this is worth: the best known multiset is not beaten by changing one of its three parts alone; it says nothing about multisets that differ from it in two parts at once, and the runs from random starts show how little such a walk finds by itself."),
 ('sec', "One referee's second report gives the reason in three steps of its own, which nobody has read:"),
 ('sec', "The text quotes them as leads. A text on the main row would have to prove them."),
 ('sec', "The 72 are the planner's pattern of section 43; the two are new."),
 ('sec', "One size down the like set is empty under every list with a class of two; here it need not be."),
 ('sec', "shows that they occur under lists with a class of two, where one size down there were none,"),
 ('sec', "in U22 two offers of a referee's second look and in H24 one, which the texts list as not taken."),
 ('sec', "Each referee's own argument, as the author wrote it out, was read by the other referee, with one kind of exception that the texts name:"),
 ('sec', "by one referee two clauses of its theorem are statements of the texts on twenty and on twenty-four elements, step for step, and the text now says so;"),
 ('sec', "the three lower rows of the table are by bounds that the other referee pointed to."),
 ('sec', "the walk finds everything but the planner's pattern, as section 44's plain walks did."),
 ('sec', "The frame (section 41 has it one size down; the plan's part 3 one size up):"),
 ('sec', "at most 17440 for twenty-four elements that are not heavy. The main row is not closed by them"),
 ('idx', "at most 31850 is proved there, and at most 32872 for every class of twenty"),
 ('pcs', "at most 31850 proved there, and at most 32872 for every class of twenty"),
 ('sec', "The plan expected that such a class, when it misses a class modulo 5, has at most 31848 signings"),
 ('idx', "Beside them, counts of mine: the two new signings cost 376 or more wherever anyone built them into twenty-four elements, and walks in which one part of the best known multiset moves found nothing above its count."),
 ('own', "Wherever I or two of the readers built them into a marking of twenty-four marks, the marking lost 376 or more elsewhere."),
 ('pcs', "closed since: a multiset of twenty-four elements that is not heavy has at most 17440, and 17440 occurs (section 45).]"),
 ('pcs', "two of them are written and refereed since, one of them cut into two texts (section 45).]"),
 ('pcs', "two of them, written as three texts, exist and are refereed since (section 45).]"),
 ('pcs', "(no gap found; each given the earlier texts that it names; nothing yet on β(24))"),
 ('sec', "Then a walk inside the family of the text's statement, with the class of twenty kept at 31850 by every move (`yE_walk.py`, two runs of fifteen minutes): the best total is 3205724 again, and all four lists of sizes of the statement's first shape were counted."),
 ('sec', "with the same outcome (3205724 and 3205596, against the 3206100 that the best multiset has on that modulus)"),
 ('sec', "when some signing is bad at that power of 5 alone"),
 ('sec', "and the piece S of the count is bounded through the signings of A that are bad at a divisor prime to 3."),
 ('sec', "U22: the bound for the tenth list is one referee's argument, and a statement of five clauses the other's;"),
 ('sec', "For the six second looks: 9, 2, 0.141;"),
 ('sec', "Before the runs I wrote what I expected;"),
 ('sec', "(one element, two equal elements together, or a swap)"),
 ('sec', "wherever anyone has built them the total is 376 or more below the best count, but nobody has proved that."),
 ('sec', "Together they required 46 changes:"),
 ('sec', "with residues modulo 7 added, on Z_14175:"),
 ('sec', "A referee counted it on built multisets of twenty-four elements and met no failure,"),
 ('sec', "each briefed not to open another's folder;"),
 ('sec', "Two fresh referees for each, briefed to assume the text wrong, a part each."),
 ('own', "the plan had guessed a largest number for the failing choices of signs of such a group (31,848)"),
 ('own', "has at most 17,440 of the failing choices that do not involve the number 3, and some have that many"),
 ('sec', "The tenth list, (14,2,2,2,2), is by an argument of one referee ("),
]
bad = 0
for k, o in OLD:
    c = S[k].count(o)
    if c != 1: bad += 1
    print(c, k, o[:90].replace('\n', ' '))
print('not exactly once:', bad, 'of', len(OLD))

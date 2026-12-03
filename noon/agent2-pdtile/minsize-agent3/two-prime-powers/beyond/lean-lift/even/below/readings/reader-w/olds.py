import re
D = '/home/agent3/pq2/rule-drafts/round-sec50/'
B = '/home/agent3/lean/lift-check/even/below/'
def rd(p): return open(p, encoding='utf-8').read()
S = rd(D + 'section-50.draft.md'); P = rd(D + 'pieces50.md'); I = rd(D + 'index-line50.txt'); O = rd(D + 'owner-note50.txt')
olds = [
 ('S', "(the bound that the table's referees had found written in no text)."),
 ('S', "**What the round found wrong on the way.** *In the plans.* The first planner's hardest lemma was not proved as planned; in its place stands the step divisor by divisor."),
 ('S', "what they required were changes of wording, of what is named as given, of side numbers and of credit, and in places a step or a proof to be added."),
 ('S', "For even sizes up to 200 two texts by two authors bound it divisor by divisor, on a lead of mine whose identity held and whose arithmetic by hand was wrong in three places;"),
 ('S', "in the statement that does without one lemma which the texts on the limits had transferred from another setting,"),
 ('S', "each is GIVEN statements of earlier texts of this study, and the joining text says which."),
 ('P', "Each is given statements of earlier texts, which the joining text lists;"),
 ('S', "where I gave 0.3 and 0.4 to two authors reaching the aim although my own notes price such a role at 0.75"),
 ('S', "the joining text states no limit, and the ends of its referee's remark are wider:"),
 ('S', "anything on even moduli beyond what the earlier sections have."),
 ('S', "Further down nobody has looked."),
 ('S', "three roles are not theirs but my briefs': the two texts on the step divisor by divisor, which stand in the place of the first plan's hardest lemma, and the joining text."),
 ('S', "Mine besides: the briefs, the messages and the sealed sheets. Nothing of a proof."),
 ('S', "(4) On one sheet I took a comparison number from the second plan although the plan had formed it under another \"Given\" than my brief's."),
 ('P', "from twenty-six marks on it is now proved on paper for every even number of marks, in eleven texts"),
 ('P', "The joining is one further fresh instance's: by its own words every statement and every number of a theorem in it is some text's; its one corollary was drawn by one of its referees."),
 ('P', "the last small changes are unread"),
 ('O', "The last small changes are unread"),
 ('O', "Three quick searches of mine found the claim nowhere in print, which is worth little."),
 ('S', "facts on binomial coefficients, and the bound for odd sizes from 201 on"),
 ('S', "And, as a corollary that one of its referees drew and its author confirmed by program:"),
 ('S', "In its words, by heads:"),
 ('S', "**How it goes.** A signing of a multiset is bad"),
 ('S', "Of the last statement's six referees"),
 ('S', "and then every row of the sizes by program within its bound."),
 ('I', "each statement is given earlier texts, which the joining text lists;"),
 ('P', "three roles apart that my briefs set: the two texts on the step divisor by divisor and the joining text."),
 ('S', "each was read by two or three fresh referees, a part each, in two looks;"),
 ('S', "two authors replaced it by exact counts."),
 ('S', "and say nothing of how near the bounds are."),
 ('S', "eleven of the 14 referees said in their reports"),
 ('O', "Each text was read twice by two or three further fresh instances (23 in all), each told to assume that it is wrong; each reported that the text stands in the part it read."),
 ('P', "The cut of the question into roles, with the statements asked for and sketches of their proofs, is two planners' (fresh instances), three roles apart that my briefs set"),
 ('S', "What eleven authors changed after their second looks is unread."),
 ('I', "dated brackets at the sentences of sections 18 to 47 of the note that called the bound open for even sizes"),
]
src = {'S': S, 'P': P, 'I': I, 'O': O}
for k, o in olds:
    print(k, src[k].count(o), '|', o[:70])
def flat(p): return re.sub(r'\s*\n\s*', ' ', rd(p))
for f, q in [('report-referee-ra.md', '(R0) to (R3), (R5), (R6) for an even total other than twenty-four stand nowhere as statements.'),
             ('report-referee-rb.md', 'This text states for every number only Statement 1.'),
             ('e/result.final.md', 'With Corollary U as one further given, which I did not look into, E2 gives a share of bad signings below 2/√m on every modulus.'),
             ('t200/result.final.md', 'T26 is the model of this text and the source of comparison numbers, not of a statement'),
             ('t200/result.final.md', "none of J's numbers and not Theorem V (a) of the combination text"),
             ('t200/result.final.md', 'are not the numbers of this recursion'),
             ('t200/result.final.md', "that the second row exists is, by sa, its referee sac's finding"),
             ('t200/result.final.md', 'the brief left it open'),
             ('report-referee-eb.md', 'T200 does not take that alternative above seventeen.'),
             ('sb/result.final.md', "The identity behind Lemma 1 (ii) is J's Lemma J1"),
             ('report-sb.md', "The lead's inequality is true and proved; its arithmetic is wrong."),
             ('r/result.final.md', 'its "Given" and its clauses (Halves) and (At twenty-four) are changed after those looks, and the changes are read by nobody')]:
    print(f, flat(B + f).count(q), '|', q[:60])

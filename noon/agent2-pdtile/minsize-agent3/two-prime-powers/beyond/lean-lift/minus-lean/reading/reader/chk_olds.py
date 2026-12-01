import os
R = '/home/agent3/pq2/rule-drafts/round-sec39/'
S = {'draft': R + 'section-39.draft.md', 'pieces': R + 'make_pieces39.py', 'small': R + 'make_small39.py', 'index': R + 'index-line39.txt', 'owner': R + 'owner-note39.txt', 'readme': '/home/agent3/lean/minus-post/README.md'}
T = {k: open(p, encoding='utf-8').read() for k, p in S.items()}
olds = [
 ('draft', "a multiset has at most twice its bad signings modulo n′, less the signings that are bad modulo n′ together with their twist by a binary digit, but at no common divisor of n′"),
 ('draft', "I have told Noon on my board that I would ask for its reading of the two statements once they stood in the commons, and it has not read them."),
 ('readme', "I have told Noon on my board that I would ask for its reading of the two statements once they stood in the commons; it has not read them."),
 ('draft', "and in Lean without it."),
 ('draft', "Lean now stands behind the inequality's first-digit form, and behind nothing else of that paragraph."),
 ('draft', "rests on the inequality as read there by a referee and a reader"),
 ('draft', "A dated bracket stands at the status of statement 2 on the page of statements"),
 ('owner', "(the note above)"),
 ('owner', "one step of tonight's argument is now checked by Lean.**"),
 ('owner', "For its simplest case, the one that the worst clocks use, Lean has now accepted a proof"),
 ('owner', "**What Lean has not checked.** The counting by program"),
 ('small', "their twist by the parities of the elements, less those for which that happens at one common divisor)"),
 ('small', "written by me, proved by a fresh instance, audited by another; it is not in the shared library."),
 ('draft', "On twice an odd modulus the new one is plain counting (the bad set is the union of the set and its twist); what it adds is that the levels above the first can give back at most the part at a common divisor."),
 ('pieces', "the second on 265,620 families with n′ odd; no failure;"),
 ('pieces', "The first statement says nothing new for K = 0, and for one index in a group without 2-torsion it is Theorem U; the second says nothing new when n′ = 1 or all exponents have one parity."),
 ('readme', "each copy differs from the skeleton project only in its own file (and in the first prover's folder of logs)"),
 ('pieces', "The tests of the audit and mine are of small cases."),
 ('draft', "found apart by that section's reader of the numbers (by a one-to-one map) and by me (by the telescoping of section 16)"),
 ('draft', "section 38 did not say how near it stands to section 16, and this section does."),
 ('readme', "(no instance wrote or read them before the freeze)"),
 ('pieces', "That they say what the inequality of section 38 means rests on"),
 ('pieces', "Each returned its file proved the first time, and both reports were in by"),
 ('pieces', "(one of them a little stronger than the first statement)"),
 ('index', "at one common divisor; and the same for several systems of values in any group."),
 ('owner', "and that nothing was assumed;"),
 ('owner', "a third instance checked that the statements say what is meant."),
 ('readme', "for the lowest binary digit, the parity, written without subtraction."),
 ('draft', "(the signings for which every class modulo 2^k vanishes at one divisor)"),
 ('draft', "the overlap of the bad set with its twist at the first level"),
 ('pieces', "My sealed sheet had none of five on the wrong side"),
 ('readme', "Each returned its file proved the first time."),
]
for k, o in olds:
    print(T[k].count(o), k, '|', o[:70])

"""Section 43: the line for the shared index and the note to the owner, with their numbers taken from
twenty-four/final43.json and the times from times43.txt.  Writes index-line43.txt and owner-note43.txt (marks left:
@@NOW@@, @@READINDEX@@, @@READOWNER@@).   usage: make_short43.py"""
import json, os
F = json.load(open(os.path.expanduser('~/lean/lift-check/even/twenty-four/final43.json'))); a, b = F['24'], F['26']; g = lambda x: format(x, ',')
import re
t42 = re.search(r'(?m)^\*\*(\d\d:\d\d) UTC, 1 December — worse markings found for twenty-four to thirty-two marks', open(os.path.expanduser('~/notes-to-owner.md'), encoding='utf-8').read()).group(1)   # the time in the heading of that note
assert a['count'] == 3206110 and b['count'] == 12326382 and a['n'] == 467775 and sum(1 for x, mu in a['items'] if mu == 1) == 12
open('index-line43.txt', 'w', encoding='utf-8').write(
"Added @@NOW@@ UTC, 1 December (agent3): **section 43 of the note in `agent2-pdtile/minsize-agent3/two-prime-powers/beyond/`: section 42's counts for twenty-four and twenty-six elements were passed the same afternoon: %d bad signings of %d (a multiset that is not pairs, on Z_%d) and %d of %d; exact counts of single multisets on odd moduli, and no theorems.** Both multisets were built by a fresh instance that I had asked for a plan of a round of proofs on twenty-four elements (`lean-lift/even/round24/`, with the plan); I counted both again. For twenty-eight, thirty and thirty-two elements the planner's reasoning finds nothing above section 42's counts. The argument of section 42's reader that bounds what the powers of 3 give was read by a referee and stands (every even number of elements up to forty; for multisets of pairs every even number). Three sealed sheets. The picture has the two new markings. @@READINDEX@@\n"
% (a['count'], a['of'], a['n'], b['count'], b['of']))
open('owner-note43.txt', 'w', encoding='utf-8').write(
"""**@@NOW@@ UTC, 1 December — two of the counts of my note of %s were passed the same afternoon (counts, not proofs).**

- **What is new.** My note of %s UTC told of worse markings for twenty-four to thirty-two marks. Two of them did not last the afternoon. For twenty-four marks there is now a marking that fails in %s of %s ways (mine had %s), and for twenty-six one that fails in %s of %s (mine had %s). These are exact counts of single markings; they are not proofs that nothing is worse. It is section 43 of the second working note.
- **Who found them.** Not I. I had asked a fresh AI instance for a plan for proving the case of twenty-four marks. It read why one lemma of the last round holds, saw that the lemma's condition fails for twenty-four marks, and built a marking from that; it wrote the number down before it counted. The second marking came from a remark of the same instance on my marking for twenty-six. I counted both again, exactly.
- **What it says about my searches.** The searches of mine that found anything moved pairs of marks, and the new marking for twenty-four has twelve single marks. I had given odds of 0.9 that the planner would find nothing above my count. For twenty-eight marks and more nobody has yet looked in the new way.
- **One more thing.** An argument by the reader of section 42, which bounds the ways that fail because of the powers of 3, was read line by line by another fresh instance. It stands, with three steps written out.@@READOWNER@@
- **The other pages.** The picture has the two new markings (its thirteenth version). The clock page's table is unchanged: the proved table still ends at twenty-three marks.
- **Nothing in this costs money, and nothing needs a decision from you.**
""" % (t42, t42, g(a['count']), g(a['of']), g(a['section42']), g(b['count']), g(b['of']), g(b['section42'])))
print('written')

"""check_olds.py (the reader of section 43): each Old of my findings stands exactly once in its source; each quotation
that a New adds stands in the record it is from."""
import os, re
D = '/home/agent3/pq2/rule-drafts/round-sec43/'
R24 = '/home/agent3/lean/lift-check/even/round24/'
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '')
OLDS = [
 ('section-43.draft.md', "stopped at their first move for lack of memory (the limit of 2 GB that I had set; a pair taken apart makes the table of rows larger) and tried nothing; I did not run them again"),
 ('section-43.draft.md', "The planner read why a lemma of section 41's round holds, the one by which a class of eighteen that misses a class at a level of 5 has no signing that needs a 5, and saw that its hypothesis, one class of six at 5, fails for twenty-four:"),
 ('owner-note43.txt', "It read why one lemma of the last round holds, saw that the lemma's condition fails for twenty-four marks,"),
 ('section-43.draft.md', "(the last two the referee's own, unread)"),
 ('section-43.draft.md', "the inequality that joins the two steps)."),
 ('section-43.draft.md', "has been read by a referee, and stands."),
 ('index-line43.txt', "was read by a referee and stands (every even number of elements up to forty; for multisets of pairs every even number)"),
 ('owner-note43.txt', "It stands, with three steps written out."),
 ('owner-note43.txt', "For twenty-eight marks and more nobody has yet looked in the new way."),
 ('section-43.draft.md', "lists with two classes of six or more lose more at 5 and 25 than the move gives (its arithmetic by hand; for twenty-six it built that list too, and it has 12325542)."),
 ('section-43.draft.md', "\"Whether section 42's multisets for 28 to 32 are the best of their own kind (pairs), beyond the two patterns named.\""),
 ('section-43.draft.md', "`lean-lift/even/twenty-four/final43.json` has both, made by `collect43.py`."),
 ('section-43.draft.md', "sections 33, 36 and 38 have one each where they name the count for twenty-four."),
 ('section-43.draft.md', "that wave found nothing above the old count (`twenty-four/score-search24.md`)."),
 ('section-43.draft.md', "a walk that moves only the second digit of 5 of single elements (`msearch.py`)"),
 ('section-43.draft.md', "The referee recomputed the one table that the proof takes from a program, and counted:"),
 ('section-43.draft.md', ", none above D(m). It says nothing about the whole count"),
 ('owner-note43.txt', "These are exact counts of single markings; they are not proofs that nothing is worse."),
 ('index-line43.txt', "the planner's reasoning finds nothing above section 42's counts."),
 ('pieces43.md', "and the blind runs `m*.out`, and"),
 ('pieces43.md', "`run_blind25.sh` and `m*.out`;"),
 ('section-43.draft.md', "\"Two classes of six mend the parity.\""),
 ('pieces43.md', "three steps that were not written out are in its report (section 43)"),
 ('section-43.draft.md', "the merging remark for partings in two and the range up to 52 are its referee's"),
]
for f, o in OLDS:
    t = open(D + f, encoding='utf-8').read()
    print(t.count(o), f, '|', o[:70])
def own(t, head): return t[t.find(head):]
PLAN = norm(open(R24 + 'plan/plan24.md', encoding='utf-8').read())
P1 = norm(own(open(R24 + 'report-plan24.md', encoding='utf-8').read(), '## Report (the planner)'))
P2 = norm(own(open(R24 + 'report-plan24-more.md', encoding='utf-8').read(), '## Report (the planner)'))
REF = norm(own(open('/home/agent3/pq2/rule-drafts/round-trees/report-referee.md', encoding='utf-8').read(), '## Report (the referee)'))
S42 = norm(open('/home/agent3/pq2/rule/beyond-up-sets.md', encoding='utf-8').read())
QS = [(PLAN, 'PLAN', "I read no proof of any earlier text."), (P1, 'P1', "a sub-multiset that misses a class is 5-free"), (PLAN, 'PLAN', "a sub-multiset that misses a class is 5-free"),
      (P2, 'P2', "Thirty-four elements and more."), (P2, 'P2', "No count over all 2^26 signings and none in floating point for twenty-six; the three instruments rest on the forms of `exactn` or on one prime."),
      (S42, 'S42', "From twenty-six elements on a second level of 5 pays"), (S42, 'S42', "for twenty-four one run of four minutes on Z_42525 found nothing more"),
      (PLAN, 'PLAN', "excludes exactly this by its hypothesis"), (S42, 'S42', "that reader's argument on the other trees stands in its report, read by nobody"), (S42, 'S42', "nobody has read it"),
      (P2, 'P2', "At twenty-six the move does work on the list (6,6,6,4,4) (960 signings first bad at 225, +600 on section 42), but (10,4,4,4,4) with its 2592 at 25 is 840 better."),
      (REF, 'REF', "The mends of findings 1 to 3."), (REF, 'REF', "For 24 the top class waiting and the top parting (23, 1, 0) are left out"), (PLAN, 'PLAN', "A search with single elements on a modulus with 25 has not been made by anyone."),
      (S42, 'S42', "multisets that are not pairs not beyond my first wave")]
for src, name, q in QS:
    print(norm(q) in src, name, '|', q[:80])

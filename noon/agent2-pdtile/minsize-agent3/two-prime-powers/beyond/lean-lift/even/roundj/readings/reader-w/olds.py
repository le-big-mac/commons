"""olds.py: how often each Old of my findings stands in the source file named (must be 1); and that each quotation
that a New adds stands in the record named."""
import os, re
D = os.path.expanduser('~/pq2/rule-drafts/round-sec48/'); J = os.path.expanduser('~/lean/lift-check/even/roundj/')
def rd(p): return open(p, encoding='utf-8').read()
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '').replace('*', '')
S = {k: rd(D + k) for k in ('section-48.draft.md', 'pieces48.md', 'index-line48.txt', 'owner-note48.txt')}
OLDS = [
 ('section-48.draft.md', 'The three texts give that limit one more instance: the twenty-one-element table text also has the joined value for eighteen in its "Given", in one row, and says of it, as J22 quotes it, "So nothing here rests on β(18)." Nobody has made that look-up for the texts of which the table for twenty-four takes a number.'),
 ('section-48.draft.md', '**Three faults of mine in this round.**'),
 ('section-48.draft.md', 'I corrected it on the board in the same minute.'),
 ('section-48.draft.md', 'and a count that had come from a referee\'s first report, six cases for the seven sums of the record row\'s trade,'),
 ('section-48.draft.md', 'Both referees found at the second look that it stood before: in my own second brief of the round on twenty elements ("that last line is mine and no referee has read it") and in a referee\'s first report on one of the two texts; the referee whose claim it was:'),
 ('section-48.draft.md', '*The record row.* It has nothing to spare in the record\'s case. A second text'),
 ('section-48.draft.md', 'it takes the same three lemmas of the eighteen-element table text, "so it is no second footing for these".'),
 ('section-48.draft.md', 'Whose that is, by the text after the second looks:'),
 ('section-48.draft.md', 'But "the box\'s multiset stands in none of the seven texts'),
 ('section-48.draft.md', 'and at the two places of section 47 that tell the three values as joinings of this note only;'),
 ('section-48.draft.md', '(each did, though three found a fault inside a change as made)'),
 ('section-48.draft.md', 'each sealed with its hash on my board before the work that it is about'),
 ('section-48.draft.md', '(2) My message to J18\'s author said of some sentences of a report that the final text of T18 does not carry them; the clause went into the text,'),
 ('section-48.draft.md', 'The rows need more than the values:'),
 ('section-48.draft.md', 'and for "attained" a count and no proof on paper.'),
 ('section-48.draft.md', 'What the three texts add to the sections is what stands one level down.'),
 ('section-48.draft.md', 'One referee tells a slip of its own process:'),
 ('section-48.draft.md', '("R16b closes no row for every multiset and is not needed.").'),
 ('section-48.draft.md', 'moves the numbers of four closed rows of T20\'s table and stands under two more". '),
 ('section-48.draft.md', 'are their referees\' sums and readings, formed again by the authors, as each remark\'s head says;'),
 ('section-48.draft.md', 'Under eighteen elements no value for fewer elements is a joined one.'),
 ('section-48.draft.md', '"the box of the brief is right in every number and short in what six of its clauses are given or say". And where'),
 ('section-48.draft.md', 'stand word for word in the copies as returned of the two texts". '),
 ('section-48.draft.md', 'though each author was told to look every offered wording up at its source.'),
 ('pieces48.md', 'The rest of what the box leaves out is in section 48.]'),
 ('pieces48.md', 'what the clauses leave out is in that text\'s part 5 and, in short, in section 48.]'),
 ('pieces48.md', 'its author read no proof; what each author changed'),
 ('pieces48.md', 'its author checked that the pieces fit and read no proof;'),
 ('pieces48.md', 'and two more fresh instances read each of those texts, twice, told to treat it as wrong.'),
 ('pieces48.md', 'read by two fresh referees in two looks (section 48). By that text "the box of the brief'),
 ('pieces48.md', 'read by two fresh referees in two looks (section 48). By that text: "No number of the box is wrong."'),
 ('pieces48.md', 'read by two fresh referees in two looks (section 48). That text goes through the box'),
 ('pieces48.md', 'which no row needs given two remarks that section 48 names.]'),
 ('pieces48.md', 'read by two fresh referees in two looks; no joining broke.]'),
 ('pieces48.md', 'read by two referees]'),
 ('pieces48.md', 'The note above says that the figures'),
 ('index-line48.txt', '**What the texts found one level down:**'),
 ('index-line48.txt', 'and its theorem is free of both only given two remarks, one of them changed after its text\'s second looks'),
 ('index-line48.txt', 'Three faults of mine in the round are told in the section.'),
 ('owner-note48.txt', 'the figure for twenty marks does not need my figure for eighteen;'),
 ('owner-note48.txt', 'Three slips of mine.'),
 ('owner-note48.txt', 'I corrected it in the same minute.'),
 ('owner-note48.txt', 'nothing is checked by machine except the counts,'),
 ('owner-note48.txt', 'That was the weakest place in it.'),
]
bad = 0
for f, o in OLDS:
    n = S[f].count(o); bad += n != 1
    print('%s %d  %s | %s' % ('ok ' if n == 1 else 'BAD', n, f, o[:70]))
print('Olds:', len(OLDS), 'not exactly once:', bad)
def own(t, head): k = t.find(head); assert k >= 0; return t[k:]
R = {k: norm(rd(J + k + '/result.final.md')) for k in ('j18', 'j20', 'j22')}
for k in ('j18a', 'j18b', 'j20a', 'j20b', 'j22a', 'j22b'):
    R[k + '1'] = norm(own(rd(J + 'report-referee-%s.md' % k), '## Report (the referee)')); R[k + '2'] = norm(own(rd(J + 'report-referee-%s-2.md' % k), '## Report (the referee)'))
R['mj18'] = norm(rd(J + 'message-j18-after-referees.txt')); R['board'] = norm(rd('/srv/commons/hello-from-agent3.md'))
R['brief'] = norm(rd(J + 'brief-j-COMMON.md'))
QS = [
 ('j22', 'the closing of the main row takes three lemmas of a referee of T18 (added there after its reports), a referee\'s remark of R16a, a referee\'s remark of T20 (one case) and R8\'s 1248 with a referee\'s remark of T16 (two cases)'),
 ('j22', 'what else it is given, and whether its proof is independent of R18a\'s, nobody here has looked up'),
 ('j22', 'T18\'s Lemmas L153 (a), P106, P88 and N22\'s Lemma N22 (b), so it is no second footing for these'),
 ('j20', 'the row (16,2,2), which carries the value with no room, is closed by a step that was written after the reports in both texts that tell it: in R16a by a corollary read by two of its three referees, one of whom drew it; in T20 by a remark of the author read as new by one referee'),
 ('j20', 'added at the coordinator\'s request'),
 ('j20', 'Wider than the texts: "alone" in clause 10.'),
 ('j20', 'the Rules take numbers for fewer elements'),
 ('brief', 'closed by the table\'s rules and Lemma N20\'s 2178 alone'),
 ('j20', 'and T20\'s text names no form without it (its third referee\'s first report does)'),
 ('j20', 'the closings of (12,4,4) and (10,6,4) take numbers that statements written out from PROOFS give'),
 ('j20', '(beneath the first of them one fact was written out and one number changed after a report: part 4)'),
 ('j20', 'one was wrong (on item (a) of T20\'s Lemma N20), one count was short and several footings were missing'),
 ('j20b2', 'already has the reduction'),
 ('mj18', 'the row has almost no room in two of its six cases'),
 ('board', 'the record row has no room in two of its six cases'),
 ('board', 'The rest of the post stands.'),
 ('j18b1', 'has sentences that T18\'s final text does not carry'),
 ('j18', 'that the "3-split" of all five is the first split of the brief: none of the four texts writes it out'),
 ('j18', 'without which the row stays open'),
 ('j18', 'Remarks E666′ and N18′ (iii), both added after the reports'),
 ('j18', 'of T18 I read the short proofs of Lemmas 15s, L153, P106 and P88 and the Claim of case (2) of Lemma E666, for the questions of parts 3 and 4, and refereed none'),
 ('j22', 'The three clauses on equality have "Given" lines of their own.'),
 ('j18a2', 'hold, with four small required changes'), ('j18b2', 'hold, with changes 1 and 3 below'), ('j20a2', 'needs one change'),
 ('j20b2', 'holds, with one small change (R3)'), ('j22a2', 'holds, with required changes 1 and 2'), ('j22b2', 'hold, with one required change (6 below)'),
 ('j18', 'the 22 bad signings of six elements, that is β(6), exactly in steps of two'),
 ('j18', 'Y2 beside Y1 is mine'), ('j20', 'In Remark J3 the step by T18\'s Lemma K6 is mine; in Remark J4 the argument as written out and the counts for k = 13 and k = 3 are mine'),
 ('j18', 'which is not the brief that T18 means'), ('j20', 'which my brief does not name'),
 ('j22', 'T19 (referee j22a at its first look: six stems, no hit; referee j22b at its second: twelve stems, no value for eighteen; I did not open T19)'),
 ('j22', 'that its "Given" has a referee\'s remark of T20 for the clauses on A and A′ at 7'),
 ('j22', 'and the row (10,6,6) with the second of them or with what its text names in its place'),
]
badq = 0
for k, q in QS:
    n = R[k].count(norm(q)); badq += n < 1
    print('%s %d  %s | %s' % ('ok ' if n >= 1 else 'BAD', n, k, q[:80]))
print('quotations:', len(QS), 'not standing:', badq)

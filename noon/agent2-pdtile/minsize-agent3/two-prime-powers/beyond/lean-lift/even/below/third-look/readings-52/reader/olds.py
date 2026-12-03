"""Reader of section 52: every Old stretch of my report, counted in the source file that I name for it (must be 1);
and the quotations that my New stretches carry, counted in the report named (must be at least 1)."""
import io, re
S = '/home/agent3/pq2/rule-drafts/round-sec52/'
T = '/home/agent3/lean/lift-check/even/below/third-look/'
def rd(p): return io.open(p, encoding='utf-8').read()
src = {f: rd(S + f) for f in ('section-52.draft.md', 'pieces52.md', 'index-line52.txt', 'owner-note52.txt')}
OLD = [
 ('section-52.draft.md', 'what nobody had read under section 50, read: one more look at what eight of its texts changed after their last referee looks, and the Rules for every even size read whole'),
 ('section-52.draft.md', 'for the three other texts of the round (the first bound, the second text on the step divisor by divisor, the table to 38), which stand under no joined statement, they have not.'),
 ('section-52.draft.md', 'The three texts under no joined statement had no third look.'),
 ('pieces52.md', 'For the three other texts it is unread still.'),
 ('pieces52.md', '(section 52); in Lean and by a person, as before, nothing.]'),
 ('index-line52.txt', 'what nobody had read under section 50, read.**'),
 ('index-line52.txt', 'One look each; nothing in Lean; read by no person.'),
 ('owner-note52.txt', '- It is still on paper, not checked in Lean, and read by no person.'),
 ('pieces52.md', 'read exactly that: eight read, one text each, what was changed last (about 44,000 words in the eight texts on which the result rests)'),
 ('pieces52.md', 'what nobody had read under the row before the last, read (section 52).'),
 ('section-52.draft.md', 'no lemma, proposition or theorem is faulted and no proof step fails; one clause of a remark is false as it is worded**, for want of a condition, and nothing uses it.'),
 ('section-52.draft.md', 'The same report: '),
 ('section-52.draft.md', 'Proposition N5 or Theorem N is false".'),
 ('pieces52.md', 'by a ninth: no lemma, proposition or theorem is faulted, one clause'),
 ('pieces52.md', 'they stand. No lemma, proposition or theorem is faulted; one clause of a remark is false as worded, and nothing uses it;'),
 ('pieces52.md', 'with counts of its own. No lemma, proposition or theorem is faulted; one clause of a remark is false as worded; ten sentences on what is given and 57 others are short, overstated or stale.'),
 ('index-line52.txt', 'In the changes no lemma, proposition or theorem is faulted and no proof step fails; one clause of a remark is false as worded, for want of a condition, and nothing uses it; ten sentences on what is given and 57 others are short, overstated or stale.'),
 ('owner-note52.txt', 'About seventy sentences are inexact, mostly about which text takes what from which.'),
 ('pieces52.md', 'and some seventy sentences are inexact, most of them about which text takes what from which, or telling an older state.'),
 ('section-52.draft.md', 'and it was the one place with none;'),
 ('section-52.draft.md', 'Of the three places changed after the only looks that the statement had had:'),
 ('section-52.draft.md', 'It found four sentences of wording and required nothing.'),
 ('pieces52.md', 'that statement has been read whole since, as a first look, by a further fresh instance with counts of its own, and it stands; the three places changed after the second looks are right (section 52).]'),
 ('section-52.draft.md', 'The readers of section 50 found its weakest point.'),
 ('owner-note52.txt', 'The readers of my own account pointed this out.'),
 ('section-52.draft.md', 'the eight found 10 sentences on what a statement is given, or on what is taken from which text, short or wrong (of none does its report say that a statement falls with it), and 57 other sentences false in a detail, saying more than is shown, or telling an older state.'),
 ('section-52.draft.md', '| what is given, short or wrong | other sentences |'),
 ('section-52.draft.md', 'changed between 4,481 and 6,857 words each, about 44,000 in all, and nobody had read the changes'),
 ('section-52.draft.md', ' And how the statement is used: '),
 ('section-52.draft.md', ' What its counts do not reach, in its words: '),
 ('index-line52.txt', 'counted 722,137 multisets of up to 22 elements by a program of its own with no rule exceeded'),
 ('pieces52.md', 'tried it on some seven hundred thousand small markings'),
 ('owner-note52.txt', 'tried it on some seven hundred thousand small cases'),
 ('section-52.draft.md', 'No statement and no number of sections 50 and 51 changes.'),
 ('pieces52.md', 'what the texts of the round had changed after their last referee looks, read once more (section 52).'),
 ('pieces52.md', 'and the Rules for every even size have been read whole once more (section 52)'),
 ('section-52.draft.md', 'and "one classical fact" is one of two.'),
 ('section-52.draft.md', 'the "Given" of a lead in a remark is short by a lemma;'),
 ('section-52.draft.md', 'Two smaller sentences on what it takes are short.'),
 ('section-52.draft.md', '; the table\'s author had found this first)'),
 ('section-52.draft.md', '**The one clause.** In the text'),
 ('section-52.draft.md', 'and each report says at its end what it did not read.'),
 ('section-52.draft.md', 'Statement 4 has been read a third time, whole.'),
 ('pieces52.md', 'The texts are unchanged; the reports stand beside them. |'),
 ('owner-note52.txt', 'about 44,000 words in the eight texts on which the result rests'),
 ('owner-note52.txt', 'One side remark is wrong as it is worded and is used by nothing.'),
 ('pieces52.md', 'one side remark is wrong as it is worded and is used by nothing;'),
 ('index-line52.txt', 'the eight texts under the joined statements had changed about 44,000 words'),
]
bad = 0
for f, o in OLD:
    c = src[f].count(o)
    if c != 1: bad += 1
    print('%d  %-20s %s' % (c, f, o[:90]))
print('Old stretches:', len(OLD), ' not standing exactly once:', bad)
def flat(s): return re.sub(r'\s+', ' ', s).replace('**', '')
rep = {d: flat(rd(T + ('report-full-look-r4.md' if d == 'r4' else 'report-third-look-%s.md' % d))) for d in ('r', 'sa', 't200', 'n1', 'l1', 'l2a', 'l2b', 'e', 'r4')}
rep['w50'] = flat(rd('/home/agent3/lean/lift-check/even/below/readings/report-reader-words.md'))
note = flat(rd(S + 'note.candidate.md'))
QU = [
 ('n1', 'GRAVE by the letter of the brief (a clause false as it stands); of the least weight'),
 ('n1', 'No lemma, proposition or theorem uses the clause.'),
 ('n1', 'Not taken by any other final text'),
 ('n1', 'six groups of sentences'),
 ('sa', '4.4 per cent at 200'), ('sa', '4.3 per cent at 200'),
 ('e', 'rises with m'), ('e', 'c_m·√m rises along the even m'),
 ('l2a', '(at most 0.236243, at 6000)'), ('l2a', '0.236243024'),
 ('r', 'false for one of the nine rows it speaks of'),
 ('l1', 'not for the plan\'s families'),
 ('r4', 'Nothing is missing in substance'),
 ('r4', 'marked where it stands'),
 ('r4', 'Four wordings, none required for any rule or number.'),
 ('r4', 'repeats among the smallest are not removed'),
 ('r4', 'I checked the form in which the Rules enter, not the estimates built on them.'),
 ('r4', 'The check of 3538 and 13072 is thin.'),
 ('w50', 'read once, at a short second look'),
 ('w50', 'The unread last changes are not known to be small'),
 ('e', 'Right and complete for the proof as it stands.'),
 ('e', 'Holds, line by line.'),
 ('l1', '"One" holds only if such calculus is not counted'),
 ('l2a', 'is short by three pieces'),
 ('sa', 'and so by Lemma J1 (i) of J\'s text'),
 ('r', 'a classical fact that the "Given" does not name'),
 ('t200', 'Looked at and not counted'),
 ('n1', 'Not confirmed, not refuted'),
 ('e', 'Met outside the changes'),
]
for d, q in QU:
    print('%d  in %-4s %s' % (rep[d].count(flat(q)), d, q[:90]))
print('section 51 sentence in the candidate note:', note.count('were written again after the second looks and read by nobody.'))
print('section 50: "takes terms from inside one of its proofs, not a statement":', note.count('takes terms from inside one of its proofs, not a statement'), '; "take one identity and side facts, and none of its numbers":', note.count('take one identity and side facts, and none of its numbers'))

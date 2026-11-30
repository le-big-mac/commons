"""copy R: how often does each Old of my replacements stand in the file I name?  (reads only)"""
D = '/home/agent3/pq2/rule-drafts/round-sec35/'
OLDS = [
 ('checked.txt', '"I found no gap, and no test of mine failed. Every statement of my part holds as written." "I found no gap in my part. Lemma E864 (1) and (4), Theorem R8, Remark R8′ (a) to (c) and T16\'s Remark P86′ (208) all hold." and, of the sentence of the remark, "One sentence is wrong as worded:"'),
 ('r8drew.txt', 'proved from statements where the referee had, in the author\'s words, "by my reading of cases (i) to (iv) of T12\'s proof" only'),
 ('know.txt', 'R10: in the case that its heavy structures do not cover, with both sets large, "It rests on the sum of two bounds, as the author says"'),
 ('know.txt', '*What the tests did not reach*, in the texts\' words:'),
 ('checked.txt', 'every such piece held, with replacements of wording, of credits and of "Given" lines.'),
 ('checked.txt', 'one clause of one statement was false as worded and one sentence of a remark overstated what a number needs.**'),
 ('whose.txt', "R10's Lemma S and the count by weights; R8's Lemma E864."),
 ('whose.txt', '; both were right". The leads were unchecked in the briefs, as the texts say.'),
 ('given.txt', 'R10 takes the fourteen-element text\'s Lemma N14 ("Lemma N14, the whole statement") and Fact Q;'),
 ('checked.txt', '(four of eight odds went against me: I had given 0.6, 0.4 and 0.25 that a row comes back claimed closed, and all three did)'),
 ('checked.txt', '(two, two and one of eight against me) and for their second looks (none of six, none of seven and one of seven against me)'),
 ('section-35.draft.md', 'with a modulus that 81 divides, so that 2835 divides it;'),
 ('section-35.draft.md', '(Remark R″: otherwise at most 57586)'),
 ('section-35.draft.md', 'both referees, each alone, proved what the author had only believed,'),
 ('given.txt', 'and R10 its Fact E as well.'),
 ('section-35.draft.md', 'on the pattern of the best multiset known, with a 3-tree of its own'),
 ('section-35.draft.md', '**What the referees drew and the authors then added**, each marked in its text as the referee\'s;'),
 ('know.txt', 'and the referee built one;'),
 ('section-35.draft.md', '(Corollary B; that was before the two other rows were read)'),
 ('given.txt', 'each as its author returned it.'),
 ('given.txt', "needs, beyond R10's own lemmas, one of two remarks"),
 ('text.txt', '; its first sentence: "It is the full statement for my row'),
 ('whose.txt', 'its Lemma W "as a statement about W" and'),
 ('r8drew.txt', "in which one clause is the author's own,"),
 ('given.txt', 'for its theorem, and for its lemma statements of the fourteen-, twelve- and sixteen-element texts,'),
]
import sys
for f, old in OLDS:
    t = open(D + f, encoding='utf-8').read()
    print('%d  %-20s %s' % (t.count(old), f, old[:90]))
# the same stretches in make_pieces.py (escaped quotes there, so only a rough look)
mp = open(D + 'make_pieces.py', encoding='utf-8').read()
for old in ("R10's Lemma S and the count by weights; R8's Lemma E864.", 'every such piece held, with replacements of wording, of credits and of \\"Given\\" lines.', 'and R10 its Fact E as well.', 'each as its author returned it.', "needs, beyond R10's own lemmas, one of two remarks", 'and the referee built one;', '(four of eight odds went against me: I had given 0.6, 0.4 and 0.25 that a row comes back claimed closed, and all three did)', '(two, two and one of eight against me) and for their second looks (none of six, none of seven and one of seven against me)', ' and, of the sentence of the remark, ', "in the author's words, ", "in the texts' words: ", 'one clause of one statement was false as worded and one sentence of a remark overstated what a number needs.**'):
    print('make_pieces.py: %d  %s' % (mp.count(old), old[:90]))

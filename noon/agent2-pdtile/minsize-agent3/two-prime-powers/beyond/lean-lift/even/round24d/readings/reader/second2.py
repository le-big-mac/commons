"""second2.py: second look.  (1) each Old of my second report once in the file named, as the files now stand;
(2) the quotations of my new replacements at their sources; (3) the sums that the section cites, by program;
(4) the lists of required changes that I read at the first look, named one by one.  Reads only."""
import re
R = '/home/agent3/pq2/rule-drafts/round-sec46/'; E = '/home/agent3/lean/lift-check/even/'; D = E + 'round24d/'
F = {'S': 'section-46.draft.md', 'P': 'pieces46.md', 'I': 'index-line46.txt', 'O': 'owner-note46.txt', 'D': 'read46-draft-of-the-reader.txt'}
T = {k: open(R + f, encoding='utf-8').read() for k, f in F.items()}
OLD = [
 (1, 'S', "What was false as written changed no bound:"),
 (2, 'S', "The first of them required what the paragraph \"What the statement rests on\" above tells:"),
 (3, 'S', "with Z20's sentence above this gives at most 32346"),
 (3, 'S', "is at most 32346 by Z20b with Z20's sentence, and"),
 (4, 'S', "the footing told above (the sentence of Z20's Theorem 7 with the referees' remarks behind it, and the passage of Z20's proof behind the trade) has not been read again by anyone outside this round."),
 (5, 'S', "a step missing in the proof of a clause added to Z20b,"),
 (6, 'S', "it lacked a seventh necessary condition and had lost its \"given (Z1) or Lemma Y20\" in three places:"),
 (7, 'S', "the map asks six lemmas and seven texts: nine texts in all,"),
 (8, 'S', "where a number of a statement was asked to change, it got smaller."),
 (9, 'D', "the lists of required changes of eight of them"),
 (9, 'D', "With programs of its own it took the word counts, the hashes, the minutes between the time files and the sums that the section cites,"),
 (10, 'S', "without that condition the statement fails, as the text now says at its referee's request)"),
 (11, 'S', "a referee of Z20, whose text says that this road \"would give 32328\")"),
 (12, 'S', "R20a's own proof of that number is R16a's (\"nothing of it is mine\")"),
 (13, 'S', "each referee then took a second look, held its own changes against the revised text and read the OTHER referee's arguments as the author had written them out. The second looks were short"),
 (13, 'S', "with its clauses asserted by program, and each referee counted with a counter of its own; by the texts' accounts"),
 (14, 'S', "referees of such texts make numbers smaller, not larger;"),
 (15, 'I', "and the text says so in its first sentence; it is a statement"),
 (15, 'P', "it rests on a sentence of Z20's Theorem 7 and the referees' remarks behind it)."),
 (16, 'O', "Eight others, told to treat the texts as wrong, read half a text each,"),
 (17, 'S', "each scored by a program whose quotations are asserted to stand in the reports"),
]
bad = 0
for n, k, old in OLD:
    c = T[k].count(old); bad += (c != 1); print('%2d %-32s count %d %s | %s' % (n, F[k], c, 'ok' if c == 1 else 'NOT ONCE', old[:60]))
print('Old stretches:', len(OLD), ' not exactly once:', bad)
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '').replace('*', '')
def rd(p, own=False):
    t = open(p, encoding='utf-8').read()
    if own: t = t[t.index('## Report ('):]
    return norm(t)
SRC = {'z20b': rd(D + 'z20b/result.final.md'), 'r20a': rd(D + 'r20a/result.final.md'), 'r20h': rd(D + 'r20h/result.final.md'),
       'r20ha2': rd(D + 'report-referee-r20ha-2.md', True), 'z20ba2': rd(D + 'report-referee-z20ba-2.md', True),
       'scoreau': rd(D + 'score-authors24d.md'), 'MAP3': rd(E + 'round24e/plan24-third.md')}
Q = [('z20b', 'has the same slip'), ('r20ha2', 'Clauses I could not confirm at their own source'), ('r20a', 'No bound was wrong'),
     ('z20ba2', 'without its hypothesis'), ('z20ba2', 'no gap found'), ('scoreau', 'Scored on the four texts as returned'),
     ('z20b', 'Statements 5 and 6'), ('MAP3', 'L213, L195, L996'), ('MAP3', 'the three pair lemmas'),
     ('r20h', "Change 3* (the 5174 of (π4)"), ('r20h', "Change 1* (the standing of the 32872)")]
for s, q in Q: print('%-8s %d  %s' % (s, SRC[s].count(norm(q)), q))
sums = [('22880 + 544 + 8904', 22880 + 544 + 8904, 32328), ('335920 + 4*31848 + 7714 + 30928', 335920 + 4 * 31848 + 7714 + 30928, 501954),
        ('335920 + 4*31850 + 7714 + 30928', 335920 + 4 * 31850 + 7714 + 30928, 501962), ('501954 - 376', 501954 - 376, 501578),
        ('3206110 - 501954 (the signings of sum 0)', 3206110 - 501954, 2704156), ('2**24', 2 ** 24, 16777216),
        ('3**5 * 5**2 * 7 * 11', 3 ** 5 * 25 * 7 * 11, 467775), ('61 - 47 - 1', 61 - 47 - 1, 13), ('500598 - 500526', 500598 - 500526, 72),
        ('501954 - 501666', 501954 - 501666, 288), ('384 - 8', 384 - 8, 376), ('128 + 256', 128 + 256, 384), ('43: 11 + 13 + 10 + 9', 11 + 13 + 10 + 9, 43),
        ('50: 24 + 26', 24 + 26, 50), ('6 + 7', 6 + 7, 13), ('47 + 13 + 1', 47 + 13 + 1, 61)]
from math import comb
sums.append(('C(24,12)', comb(24, 12), 2704156)); sums.append(('2*C(20,11)', 2 * comb(20, 11), 335920))
print('sums:', len(sums), ' wrong:', sum(1 for _, a, b in sums if a != b), [n for n, a, b in sums if a != b])
lists = ['z20bb (first)', 'r20ab (first; its changes 1 to 3)', 'r20ba (first)', 'z20ba-2', 'z20bb-2', 'r20aa-2', 'r20ab-2', 'r20ba-2', 'r20bb-2']
print('lists of required changes read at the first look, beside the two reports read whole:', len(lists), lists)

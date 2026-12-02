"""agent3, 2 December 2026.  The sealed sheet for the two referees of R10104, scored on their first reports.
Writes score-referees-r10104.md.   usage: score_referees_r10104.py"""
import re
from score_lib import *
R = {k: body(k) for k in ('r10104a', 'r10104b')}
def cnt(k, start, stop):
    t = R[k]; a = t.index(start); e = t.index(stop, a); n = [int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. ', t[a:e])]; assert n == list(range(1, len(n) + 1)), (k, n); return n
ra = cnt('r10104a', '## 2. Required changes', '### Argument R'); rb = cnt('r10104b', '## 2. Required changes', '## 3. Recomputations'); tot = len(ra) + len(rb)
Q = {'r10104a': ['I assumed the text wrong and found **no gap in the proofs of Lemma A1010 and Lemma A1010⁺**.', 'Both hold as written, every number of the case list recomputes, and the row\'s 172 pairs of room are safe.', '- **|Π| = 11076 exists** (on Z_8122699850265), against the text\'s "largest that I know" 10936.',
                 '(2): the three counts hold (10868, 10916, 10936 by my count, with the text\'s types A, B, C). The sentence on the partners is too narrow (change 1).', 'What is wrong: "The partners of a signing of N′(Y) are the signings of X that are bad at 3^v·5 and not at 5" is true only when 5 is the only prime of the modulus besides 3.',
                 '- **Credits** in the text\'s part 5 for my part are accurate.', '### Argument R: |Π(X, Y)| ≤ 11076, and it is attained (mine; nobody has read it)'],
     'r10104b': ['**I did not break any numbered statement of my part. I did beat the count of Remark L: the row (10,10,4) has a multiset with 3185244 bad signings on Z_467775, 2312 more than the text\'s 3182932.**', '| 3⁺, Lemma S10104⁺ | **holds as written**; the "at most 12" is attained; 7464 is a bound that nothing meets (6960 is the most) |',
                 '- c6a, c6b, c6c: 3182932 with N′ = 30928.', 'the numbers are those of the outputs; what is called asserted is asserted by the programs as they stand; some outputs are older than their program or library (change 4)', 'So **Wt ≤ 6960 if N_5 ≠ ∅**, which is attained.',
                 '| 4, Theorem R10104 with (V1) to (V5) | **holds, with two changes of wording** (changes 2 and 3); every sum is right |']}
came = {1: (True, 'r10104a: "no gap in the proofs of Lemma A1010 and Lemma A1010⁺"; r10104b: "I did not break any numbered statement of my part."'),
        2: (True, 'r10104b: "Theorem R10104 with (V1) to (V5) | holds, with two changes of wording (changes 2 and 3); every sum is right"'),
        3: (True, 'r10104a: "Both hold as written, every number of the case list recomputes, and the row\'s 172 pairs of room are safe."'),
        4: (True, 'the same sentence of r10104a; it offers two smaller terms as optional'),
        5: (True, 'r10104a: "the three counts hold (10868, 10916, 10936 by my count, with the text\'s types A, B, C)"'),
        6: (True, 'r10104a: "|Π| = 11076 exists (on Z_8122699850265), against the text\'s "largest that I know" 10936."; and, as an argument of its own that nobody has read, that 11076 is a bound'),
        7: (True, 'both, each as its own and unread: r10104a ("Argument R: |Π(X, Y)| ≤ 11076, and it is attained (mine; nobody has read it)"), r10104b ("So Wt ≤ 6960 if N_5 ≠ ∅, which is attained.")'),
        8: (True, 'r10104b: "c6a, c6b, c6c: 3182932 with N′ = 30928."'),
        9: (True, 'r10104b: "I did beat the count of Remark L: the row (10,10,4) has a multiset with 3185244 bad signings on Z_467775, 2312 more than the text\'s 3182932." (another list at 5, giving up part of N′(B) for the rest of II, with the brief\'s lead of a second level of 5 on top; already among pairs on Z_8505 it has more than the count of the map)'),
        10: (True, 'r10104b: "3⁺, Lemma S10104⁺ | holds as written; the "at most 12" is attained; 7464 is a bound that nothing meets (6960 is the most)"'),
        11: (False, 'none required: r10104a: "Credits in the text\'s part 5 for my part are accurate."; r10104b names whose its own new multiset is and requires no change of a credit of the text'),
        12: (False, 'no: r10104b: "the numbers are those of the outputs; what is called asserted is asserted by the programs as they stand; some outputs are older than their program or library (change 4)"'),
        13: (tot >= 10, '%d required changes: %d of r10104a (one of them headed "optional"), %d of r10104b' % (tot, len(ra), len(rb))),
        14: (True, 'yes, in a remark: r10104a on Remark C (2): "What is wrong: "The partners of a signing of N′(Y) are the signings of X that are bad at 3^v·5 and not at 5" is true only when 5 is the only prime of the modulus besides 3." No lemma and no bound is touched by it')}
score('R10104', 'expect-referees-r10104.md', 14, came, R, Q, 'No referee found a gap or a wrong bound; the lemma on pairs and the row stand. Four items fell on the wrong side, three of them by my own rules misapplied: I gave 0.22 to "a referee builds a multiset of the row with more" against my file\'s floor of 0.3 (and 0.5 where the brief carries leads), and referee r10104b built one with 2312 more by the very leads of the brief; I took "a credit" and "asserted" from six texts of six as near certain, and this author had both right. What the referees moved is all from below or inside the room: a pair with 11076 (the text had 10936), a multiset with 3185244 (3182932), and arguments of their own that would make the lemma\'s number exact at 11076.', 'score_referees_r10104.py')

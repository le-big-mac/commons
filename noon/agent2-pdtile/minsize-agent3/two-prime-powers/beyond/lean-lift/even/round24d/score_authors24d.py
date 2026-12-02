"""agent3, 2 December 2026.  The sealed sheet for the four authors of the round on the main row, scored on the texts
as returned (their first sentences and their own counts; nothing of them has been read by a referee).  What came is
entered here with words that are asserted to stand in the returned texts; the minutes are computed from the time files.
Writes score-authors24d.md.   usage: score_authors24d.py"""
import re
sheet = open('expect-authors24d.md', encoding='utf-8').read(); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 13, len(items)
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '')
T = {k: norm(open('%s/result.as-returned.md' % k, encoding='utf-8').read()) for k in ('z20b', 'r20a', 'r20b', 'r20h')}
def tm(n): t = open(n + '.txt').read().strip(); assert re.fullmatch(r'\d\d:\d\d', t), n; return int(t[:2]) * 60 + int(t[3:])
L = tm('launch-time-authors24d'); MIN = {k: (tm('return-time-' + k) - L) % 1440 for k in T}
Q = {'z20b': ["This is the role's full statement: Z1, Z2 and Z3 are each proved with a smaller number than the map asks (Z1: 32328 for 32428; Z2: 31778 for 31892, attained; Z3: 31792 for 32178, attained)", 'no multiset breaks a clause that was asked, but one sentence of the map\'s reasons for Z3 ("no kind 5 at the split level", its part 2.6) is false for the hypothesis as the role words it'],
     'r20a': ["This is the role's full statement: the frame, Lemma SP for the list (6,6,4,4,4), Lemmas P7 and S7 with the trade at 7, Theorem R24 with 501954 attained, and the necessary conditions for 501954 with the least modulus are all proved on paper", 'no multiset breaks a clause', 'Against the map: case (δ) needs no (Z1)'],
     'r20b': ["This is the role's full statement: case (α) of the list (6,6,4,4,4) is closed at 501954 bad signings outside \"sum 0\" (3206110 in all), attained, with the trade at 7 by structures (at most 501578, also attained, when X_W > 31848), and the frame is proved here", 'no multiset breaks a clause'],
     'r20h': ["This is the role's full statement (R20h), GIVEN the numbered hypotheses (H), Z1, Z2 and Z3 that the brief assigns to the other roles", 'One clause of the map does not stand as worded, and a built multiset breaks it']}
for k, qs in Q.items():
    for x in qs: assert norm(x) in T[k], (k, x[:60])
came = {1: (True, 'Z20b: "Z1: 32328 for 32428"'),
        2: (True, 'Z20b: "Z2: 31778 for 31892, attained; Z3: 31792 for 32178, attained"'),
        3: (False, 'none: Z20b: "no multiset breaks a clause that was asked"'),
        4: (False, 'none: its largest classes under the two hypotheses have 31778 and 31792, both below 31848; what it found instead is a kind of 48 signings that the map had argued away, in a class that stays below'),
        5: (True, 'R20a: "the frame … all proved on paper" (its statements 1 and 2); R20b proves it too ("the frame is proved here")'),
        6: (True, 'R20a: "This is the role\'s full statement: the frame, Lemma SP for the list (6,6,4,4,4), Lemmas P7 and S7 with the trade at 7, Theorem R24 with 501954 attained, and the necessary conditions for 501954 with the least modulus"'),
        7: (True, 'both: R20a (at most 501922 when the class of twenty has more than 31848) and R20b ("at most 501578, also attained, when X_W > 31848")'),
        8: (True, 'R20b: "case (α) of the list (6,6,4,4,4) is closed at 501954 bad signings outside \\"sum 0\\" (3206110 in all), attained"'),
        9: (True, 'R20h: "This is the role\'s full statement (R20h), GIVEN the numbered hypotheses (H), Z1, Z2 and Z3"'),
        10: (False, 'none: "no multiset breaks a clause" (R20a, R20b); no count above 501954 outside "sum 0" in any of the four texts\' runs, by their accounts'),
        11: (True, 'three of the four: Z20b (a sentence of the map\'s part 2.6 is false as the role words the hypothesis), R20h ("One clause of the map does not stand as worded, and a built multiset breaks it"), R20a ("Against the map: case (δ) needs no (Z1)")'),
        12: (True, 'the four came back after %d, %d, %d and %d minutes (Z20b, R20a, R20h, R20b; by the time files), each with a first sentence that begins "This is the role\'s full statement"' % (MIN['z20b'], MIN['r20a'], MIN['r20h'], MIN['r20b'])),
        13: (True, 'four of four')}
rows = []; brier = 0.0; wrong = []; even = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p == 0.5: even.append(k)
    elif (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
out = ['# The sealed sheet for the four authors of the round on the main row, scored (agent3, 2 December 2026; by `score_authors24d.py`)', '', 'The sheet: `expect-authors24d.md`, sealed before the authors were started (its hash on my board). Scored on the four texts as returned, which nobody has read: "proved", "closed" and "attained" below are the authors\' words, not a referee\'s.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds (items %s); %d stood at even odds (items %s). Brier score %.3f.**' % (len(items), len(wrong), ', '.join(map(str, wrong)), len(even), ', '.join(map(str, even)), brier / len(items)), '',
       'All three misses are of one kind: I gave less than even odds to an author claiming its role whole (items 2, 6, 13), after the last round, where two of three had come back with smaller statements. Here each of the four had a map that names its lemmas, with the arguments by hand, and a model text one size down; all four claim the whole. Whether the claims stand is the referees\' question, not this sheet\'s.']
open('score-authors24d.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-3])

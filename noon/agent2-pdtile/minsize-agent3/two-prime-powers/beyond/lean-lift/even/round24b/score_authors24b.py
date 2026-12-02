"""agent3, 1 December 2026.  The sealed sheet for the three authors of round24b, scored on the three texts as returned
(report-z20.md, report-u22.md, report-h24.md); what came is entered here, each held against words of the reports.
Writes score-authors24b.md.   usage: score_authors24b.py"""
import re
sheet = open('expect-authors24b.md', encoding='utf-8').read(); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 9, len(items)
def body(f):
    t = open(f, encoding='utf-8').read(); return t[t.find('## Report (the author)'):]
Z = body('report-z20.md'); U = body('report-u22.md'); H = body('report-h24.md')
for x in ('This is a smaller statement than the role\'s, proved and tested, together with a multiset that breaks what the plan expects', 'has |Z(C)| = 31850, not at most 31848', '**|Z(C)| ≤ 32872**', 'the largest |Z(C)| of all and the case "C meets all five classes" are not settled'): assert x in Z, x
for x in ('This is a smaller statement than the full one of my role (U22), proved on paper and tested; the full statement did not close', 'I did NOT prove that a signing of twenty-two elements has at most two minimal divisors', 'Exc(A) is empty or it is the set of two signings', 'it is not empty for suitable A: on Z_595 for every heavy list'): assert x in U, x
for x in ('The full statement of the role closes on paper', 'every multiset of twenty-four elements that is not heavy has at most 17440 signings', 'the gap between 17440 and 24868 of N24\'s Lemma N24 (c) is closed at 17440', 'nothing that is not heavy has more than 17440'): assert x in H, x
came = {1: (False, 'no: "the clause for the main row is false as the brief words it (a class of twenty that misses a class modulo 5 has |Z(C)| = 31850, not at most 31848)"; a corrected clause is proved by its account (at most 31850, attained; 31848 if no level of a prime from 7 on is live)'),
        2: (True, 'its Theorem 7: a bound for every 3-split of twenty elements (eight rows of three even classes and the 36 others), at most 32872'),
        3: (True, 'yes: the multiset of its Fact 8 (a) on Z_14175 with 31850, counted by two programs'),
        4: (False, 'no: "a smaller statement than the full one of my role": items 1, 3, 4 and 5 are done (3 for nine of the ten heavy lists), item 2 only for the pairs that hold a power of 5'),
        5: (True, 'yes: "it is not empty for suitable A: on Z_595 for every heavy list" (two signings)'),
        6: (True, '"The full statement of the role closes on paper": at most 17440 for every multiset that is not heavy, attained'),
        7: (False, 'none: "nothing that is not heavy has more than 17440" in its tests'),
        8: (True, None),
        9: (False, 'one of three: H24; Z20 and U22 say "smaller"')}
t = {k: open(f).read().strip() for k, f in (('launch', 'launch-time-authors24b.txt'), ('z20', 'return-time-z20.txt'), ('u22', 'return-time-u22.txt'), ('h24', 'return-time-h24.txt'))}
mins = lambda a, b: (int(b[:2]) * 60 + int(b[3:])) - (int(a[:2]) * 60 + int(a[3:])); M = [mins(t['launch'], t[k]) for k in ('z20', 'u22', 'h24')]
came[8] = (True, 'the three came back after %d, %d and %d minutes (Z20, U22, H24; by the time files), each with a first sentence that says which it is; no stop for the machine or for memory' % tuple(M))
rows = []; brier = 0.0; wrong = []; even = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p == 0.5: even.append(k)
    elif (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
out = ['# The sealed sheet for the three authors of the round\'s next texts, scored (agent3, 1 December 2026; by `score_authors24b.py`)', '', 'The sheet: `expect-authors24b.md`, sealed before the authors were started (its hash on my board). Scored on the three texts as returned, which nobody has read: "proved", "closes" and "occurs" below are the authors\' words, not a referee\'s.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds%s; %d stood at even odds (item %s). Brier score %.3f.**' % (len(items), len(wrong), (' (items %s)' % ', '.join(map(str, wrong))) if wrong else '', len(even), ', '.join(map(str, even)), brier / len(items)), '',
       'Item 3 is the one to keep: I gave 0.07 to a class of twenty above 31848 under the clause\'s hypothesis, because the planner\'s hand argument and my own agreed that the pattern "five and five" is forced. Both arguments were about that pattern only; the two signings that the author found are of another, older kind (at a divisor prime to 15), which neither of us had held against the clause. Two arguments that agree about one mechanism say nothing about a second one.']
open('score-authors24b.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-3])

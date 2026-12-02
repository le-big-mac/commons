"""agent3, 2 December 2026.  The sealed sheet for the author of the joined statement J24, scored on its text as
returned; every quotation is asserted to stand in j24/result.as-returned.md.  Writes score-j24.md.   usage: score_j24.py"""
import re, io
def rd(p): return io.open(p, encoding='utf-8').read().replace('&gt;', '>').replace('&lt;', '<')
T = rd('j24/result.as-returned.md'); words = len(T.split())
Q = ['**This is the role\'s full statement, and it is a GIVEN statement: the 61 first splits of twenty-four elements are covered, each once, by ten statements of ten final texts',
     'Briefed to assume that the joining fails, I found no row without a statement, no word that changes its meaning across the join and no circle;',
     '(b) Each of the eleven row statements is worded for every multiset of twenty-four elements on an odd modulus with the 3-split of its name, counts bad signings outside F_0, and has a number that is at most 501954.',
     '3206110 bad signings, 2704156 of sum 0, 501954 outside', '- **A multiset of twenty-four elements with more than 3206024 bad signings has the first split (20,2,2).**',
     '**28552 and 27096 rest on Proposition P24 (i), (ii) with Fact P24 and take nothing from Proposition T24; 27616 and 26984 rest on Proposition T24 and on Proposition P24 (iii), and through (iii) on Proposition A24′.**',
     'No row\'s closing needs either proposition, by each text\'s own sums', 'So twelve final texts carry Theorem J24, not thirteen.', 'none of the thirteen final texts has the list',
     'T24\'s "Given" takes "β(18), β(20) as the briefs give them" and "β(22) by the ten texts of round22 as the brief of round24b gives it", that is, joinings of earlier rounds like this one',
     '- T14\'s Remark N14′: the rows (10,8,6) and, through the second sentence of Z20\'s Theorem 7, (20,2,2).', '- R16a\'s Remark W20′ (ii): the rows (16,4,4) and (20,2,2); neither text gives a number without it.',
     '- The consequence of R1066\'s Fact Q6: the row (14,6,4).', 'It names them twice, in the "Given" of its part 1 and in the "Given" of its Statement 11:']
for x in Q: assert x in T, x
sheet = rd('expect-j24.md'); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 9, len(items)
came = {1: (True, 'its first sentence begins "This is the role\'s full statement, and it is a GIVEN statement: the 61 first splits of twenty-four elements are covered, each once, by ten statements of ten final texts"; and: "Briefed to assume that the joining fails, I found no row without a statement, no word that changes its meaning across the join and no circle;"'),
        2: (False, 'none: "(b) Each of the eleven row statements is worded for every multiset of twenty-four elements on an odd modulus with the 3-split of its name, counts bad signings outside F_0, and has a number that is at most 501954."'),
        3: (True, 'its counter: "3206110 bad signings, 2704156 of sum 0, 501954 outside"'),
        4: (True, '"A multiset of twenty-four elements with more than 3206024 bad signings has the first split (20,2,2)."'),
        5: (True, 'its list has, among others, "T14\'s Remark N14′: the rows (10,8,6) and, through the second sentence of Z20\'s Theorem 7, (20,2,2).", "R16a\'s Remark W20′ (ii): the rows (16,4,4) and (20,2,2); neither text gives a number without it." and "The consequence of R1066\'s Fact Q6: the row (14,6,4)."'),
        6: (True, '"28552 and 27096 rest on Proposition P24 (i), (ii) with Fact P24 and take nothing from Proposition T24; 27616 and 26984 rest on Proposition T24 and on Proposition P24 (iii), and through (iii) on Proposition A24′."'),
        7: (False, '"No row\'s closing needs either proposition, by each text\'s own sums"'),
        8: (True, 'several, and three of them correct my own brief: the main-row statement takes nothing of one of the four texts of its round ("So twelve final texts carry Theorem J24, not thirteen."); the record multiset is written out in no final text ("none of the thirteen final texts has the list"); the main-row text does name the two propositions that my brief said it never names ("It names them twice, in the "Given" of its part 1 and in the "Given" of its Statement 11:"); and a footing that stands in no single final text: "T24\'s "Given" takes "β(18), β(20) as the briefs give them" and "β(22) by the ten texts of round22 as the brief of round24b gives it", that is, joinings of earlier rounds like this one"'),
        9: (words > 4000, '%d words' % words)}
rows = []; brier = 0.0; wrong = []; even = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p == 0.5: even.append(k)
    elif (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
line = '**Of %d expectations %d fell on the side that I had given less than even odds%s%s. Brier score %.3f.**' % (len(items), len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', ('; item%s %s had even odds' % ('' if len(even) == 1 else 's', ', '.join(map(str, even)))) if even else '', brier / len(items))
out = ['# The sealed sheet for the author of the joined statement J24, scored (agent3, 2 December 2026; by `score_j24.py`)', '', 'The sheet: `expect-j24.md`, sealed before the brief could be built (its hash on my board). Scored on the text as returned (`j24/result.as-returned.md`), which nobody has read; every quotation below is asserted by the program to stand there. Nothing here says that the joining holds: that is its referees\' matter.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['', line, '',
       'The one miss is the item on what I did not know. Three of the things that the author found are faults of my brief: I had counted thirteen texts where the main-row statement takes statements of two of the other three texts of its round; I had written that two final texts write the record multiset out, and none does; and I had searched the main-row text for the two propositions by a phrase in the singular, where the text has them in the plural, and told the author that the text never names them. A search for a name is made by its stem.']
io.open('score-j24.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(line)

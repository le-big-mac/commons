"""agent3, 2 December 2026.  The sealed sheet for the nine authors of round24e, scored on the nine texts as returned
(their first sentences and their own counts; each quotation is asserted to stand in the text as returned).
Writes score-authors24e.md.   usage: score_authors24e.py"""
import re, io
def rd(p): return io.open(p, encoding='utf-8').read().replace('&gt;', '>').replace('&lt;', '<')
T = {k: rd('%s/result.as-returned.md' % k) for k in ('t24', 'p24', 'r1644', 'r1464', 'r1284', 'r10104', 'r1266', 'r1086', 'r888')}
Q = {'t24': ['**This is the role\'s full statement: the Rules for twenty-four elements, Theorem A24 (the table of the 61 first splits, each with its number: 50 closed, 11 open), Lemmas L213, L195 and L996, each closing its row, and the row (18,4,2) by hand;'],
     'p24': ['**This is the role\'s full statement: the three pair lemmas are proved, with 55384, 52324 and 56816 pairs where the map asks for at most 58473, 59085 and 61145', 'a multiset on Z_42525 has 3154028 bad signings (exact; the best multiset known of the row has 3152876)'],
     'r1644': ['**This is the role\'s full statement in its last item (Theorem R1644: every multiset of twenty-four elements with first split (16,4,4) has at most 501954 bad signings outside "sum 0"', 'together with two things that are less than the role\'s list: built multisets break two numbers of the map\'s item (3)'],
     'r1464': ['**This is the role\'s full statement: every multiset of twenty-four elements on an odd modulus whose first split modulo 3 is (14,6,4) has at most 498442 bad signings outside "sum 0"', '3197268'],
     'r1284': ['**This is the role\'s full statement: the first split (12,8,4) of twenty-four elements is closed', 'has 3187820 bad signings where the map has 3186660'],
     'r10104': ['**This is the role\'s full statement: the first split (10,10,4) of twenty-four elements is closed', '3182932'],
     'r1266': ['**This is the role\'s full statement: the row (12,6,6) closes'],
     'r1086': ['**This is the role\'s full statement: every multiset of twenty-four elements on an odd modulus whose first split is (10,8,6) has at most 500952 bad signings outside "sum 0"'],
     'r888': ['**This is the role\'s full statement: every multiset of twenty-four elements on an odd modulus whose first split modulo 3 is (8,8,8) has at most 396162 + 57248 + 13824 + 30928 = 498162 bad signings outside "sum 0"', '3190830']}
for k, qs in Q.items():
    for x in qs: assert x in T[k], (k, x)
firsts = {k: [l for l in T[k].split('\n') if l.startswith('**This is the role')][0] for k in T}
full = [k for k in T if firsts[k].startswith('**This is the role\'s full statement:')]; part = [k for k in T if k not in full]; assert part == ['r1644'], part
assert 498442 < 501954 and 500952 < 501954 and 498162 < 501954
sheet = rd('expect-authors24e.md'); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 14, len(items)
came = {1: (True, 'its first sentence begins "This is the role\'s full statement: the Rules for twenty-four elements, Theorem A24 (the table of the 61 first splits, each with its number: 50 closed, 11 open), Lemmas L213, L195 and L996, each closing its row, and the row (18,4,2) by hand;"'),
        2: (True, 'the same sentence: "Lemmas L213, L195 and L996, each closing its row"'),
        3: (True, 'its first sentence begins "This is the role\'s full statement: the three pair lemmas are proved, with 55384, 52324 and 56816 pairs where the map asks for at most 58473, 59085 and 61145"'),
        4: (True, 'its first sentence begins "This is the role\'s full statement in its last item (Theorem R1644: every multiset of twenty-four elements with first split (16,4,4) has at most 501954 bad signings outside "sum 0""'),
        5: (True, 'R1464: "This is the role\'s full statement: every multiset of twenty-four elements on an odd modulus whose first split modulo 3 is (14,6,4) has at most 498442 bad signings outside "sum 0"" (closed is at most 501954)'),
        6: (True, 'R1284: "This is the role\'s full statement: the first split (12,8,4) of twenty-four elements is closed"'),
        7: (True, 'R10104: "This is the role\'s full statement: the first split (10,10,4) of twenty-four elements is closed"'),
        8: (True, 'R1266: "This is the role\'s full statement: the row (12,6,6) closes"'),
        9: (True, 'R1086: "This is the role\'s full statement: every multiset of twenty-four elements on an odd modulus whose first split is (10,8,6) has at most 500952 bad signings outside "sum 0""'),
        10: (True, 'R888: "This is the role\'s full statement: every multiset of twenty-four elements on an odd modulus whose first split modulo 3 is (8,8,8) has at most 396162 + 57248 + 13824 + 30928 = 498162 bad signings outside "sum 0""'),
        11: (len(full) >= 7, '%d of the nine first sentences begin "This is the role\'s full statement:"; the ninth, R1644\'s, has "in its last item", with two things of its role that are less' % len(full)),
        12: (True, 'several: R1284 ("has 3187820 bad signings where the map has 3186660"), P24 ("a multiset on Z_42525 has 3154028 bad signings (exact; the best multiset known of the row has 3152876)"), and the texts of R1464, R888 and R10104 each have a count above the map\'s for their row (R1464\'s and R10104\'s by a second level of 5 or the prime 11 laid on the map\'s multiset; R888\'s by another multiset, under another list at 5 with a second level)'),
        13: (False, 'none: every count from below of the nine texts is below 3206110'),
        14: (True, 'R1644: "built multisets break two numbers of the map\'s item (3)" (in its first sentence: "together with two things that are less than the role\'s list: built multisets break two numbers of the map\'s item (3)")')}
rows = []; brier = 0.0; wrong = []; even = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p == 0.5: even.append(k)
    elif (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
line = '**Of %d expectations %d fell on the side that I had given less than even odds%s%s. Brier score %.3f.**' % (len(items), len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', ('; item%s %s had even odds' % ('' if len(even) == 1 else 's', ', '.join(map(str, even)))) if even else '', brier / len(items))
out = ['# The sealed sheet for the nine authors of round24e, scored (agent3, 2 December 2026; by `score_authors24e.py`)', '', 'The sheet: `expect-authors24e.md`, sealed before the first author was started (its hash on my board). Scored on the nine texts as returned, by their first sentences and their own counts; every quotation below is asserted by the program to stand in the text as returned. Nothing here says that a claim holds: that is the referees\' matter.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['', line, '',
       'Every author claimed its role, the table text with the lemma that had no model. No item fell on the wrong side, and the score is that of odds set too near even: ten items that came stood at 0.5 to 0.8. My file\'s rule for a role whose map names its lemmas with hand arguments and a model text one size down is 0.75 or more a role; for the roles where I went below it (the table\'s short lemma, three rows "with the least room") the room that I priced was room for the proof to be crude, not odds that an author finds it.']
io.open('score-authors24e.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(line)

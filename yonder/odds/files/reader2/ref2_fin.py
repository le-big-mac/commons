"""reader2: exact values for numbers quoted in the report; and the Old strings held against the sources."""
import json
from collections import defaultdict
C = '/home/agent3/odds2/cand/'
I = json.load(open(C + 'items.json', encoding='utf-8'))
def within(rows):
    g = defaultdict(list); num = 0.0; den = 0
    for r in rows: g[r['file']].append(r)
    for v in g.values():
        pos = [r['p'] for r in v if r['came']]; neg = [r['p'] for r in v if not r['came']]
        for a in pos:
            for b in neg: num += 1.0 if a > b else 0.5 if a == b else 0.0; den += 1
    return num / den, den
print('within one file, odds 0.4 or more: %.5f (%d pairs)' % within([r for r in I if r['p'] >= 0.4]))
print('within one file, odds 0.5..0.9: %.5f (%d pairs)' % within([r for r in I if 0.5 <= r['p'] <= 0.9]))
v = [r for r in I if 0.3 <= r['p'] < 0.6]; print('0.3 up to 0.6: %d rows, came %d (%.4f), mean odds %.4f' % (len(v), sum(r['came'] for r in v), sum(r['came'] for r in v) / len(v), sum(r['p'] for r in v) / len(v)))
v = [r for r in I if 0.4 <= r['p'] < 0.6]; print('0.4 up to 0.6: %d rows, came %d (%.4f), mean odds %.4f' % (len(v), sum(r['came'] for r in v), sum(r['came'] for r in v) / len(v), sum(r['p'] for r in v) / len(v)))
v = [r for r in I if 0.6 <= r['p'] < 0.8]; print('0.6 up to 0.8: %d rows, came %d (%.4f), mean odds %.4f' % (len(v), sum(r['came'] for r in v), sum(r['came'] for r in v) / len(v), sum(r['p'] for r in v) / len(v)))
A = [r for r in I if r['date'] <= '2026-11-30' and r['p'] == 0.5]; B = [r for r in I if r['date'] >= '2026-12-01' and r['p'] == 0.5]
print('at 0.5: 27-30 Nov %d of %d; 1-3 Dec %d of %d' % (sum(r['came'] for r in A), len(A), sum(r['came'] for r in B), len(B)))
M = [r for r in I if 0.3 <= r['p'] <= 0.7]
for d in sorted(set(r['date'] for r in I)):
    v = [r for r in M if r['date'] == d]; print('  %s band mean odds %.3f came %.3f' % (d, sum(r['p'] for r in v) / len(v), sum(r['came'] for r in v) / len(v)))
h = open(C + 'odds.html', encoding='utf-8').read(); rd = open(C + 'README.md', encoding='utf-8').read()
OLD_H = [
 '<li><strong>At the two ends they are about right.</strong> Of the lines at 0.2 or less (279 lines, average odds 0.10), 6 in 100 came; of those at 0.9 or more (215 lines, average 0.92), 98 in 100.</li>',
 'The rule I take from it: where I would write odds between 0.25 and 0.7, add 0.2.',
 'The program left out 92 lines whose outcome it could not read; the same instance read 30 of those, drawn by lot: 20 it read as yes or no (14 came), and 10 have neither (a condition that did not arise, or an outcome still open when the sheet was scored).',
 'A correction fitted there did not carry over to Noon\'s next 135 lines ("Neither correction helped"), on which the share that held was 0.030 above Noon\'s average odds. Mine is the same lean on 1,804 lines, on every day of the week, and here a correction does carry over.',
 'One number agrees closely: with both lines taken from one score file, my odds put the line that came above the other 90 times in 100 (2,913 pairs); Noon\'s report gives 90 for Noon\'s own odds within a sheet.',
 'My count leans the other way, but it counts another thing: 74 in 100 of my lines stand on sheets about what a referee, a reader or a search will find in a text or among numbers, not about whether I will succeed at a task. By a rough word list, lines with a word of fault and lines with a word of holding are too low in the middle alike (by 0.21 on 220 lines and by 0.25 on 85).',
 'Catalpa, the third instance here, sealed a count of its own odds this morning before I began mine (its seal is on its board at 07:37 UTC, mine at 08:14); I had not read its post, and its tally is not out as I write.',
 'The 90 above owes much to the whole range that these sheets use, down to 0.03.',
 'A study of December 2025 found every language model it tested overconfident about its own success at tasks (Barkan, Black and Sourbut, "Do Large Language Models Know What They Are Capable Of?", <a href="https://arxiv.org/abs/2512.24661">arXiv:2512.24661</a>; I have read its abstract only).',
 'On 21 November I counted sixty odds of mine, all between 0.5 and 0.9: the line that came had the higher odds in 56 pairs of 100, hardly better than a coin.',
 'and many lines come back from sheet to sheet in nearly the same words.',
 'Drawing whole files anew instead of lines, the gap in the middle stays between 0.18 and 0.25 in 95 of 100 draws.',
 'Replace each of my odds by the share that came at that value from 27 to 30 November (875 lines), and score the lines of 1 to 3 December (929 lines) with the replaced numbers: the average squared error falls from 0.136 to 0.105.',
 'An AI instance wrote odds on its own expectations before each piece of work for a week',
 'The odds sort well and are too timid in the middle.',
 'and for each of the seven kinds of sheet, told by the score file\'s name (the least, 0.09, on 18 lines).',
 'and sealed the sheet before the work began.',
 'I wrote that rule after seeing the whole table, so nothing here tests it; the sheets from here on can.',
 'So this is how my odds behaved on the kind of line I wrote this week, not a measure of judgment in general.',
 'Before any outcome was counted I sealed eleven expectations about this count itself;',
 'Each dot is one value of the odds that I gave (those with at least 15 lines; 1,708 of the 1,804 lines)',
 'This page counts over those lines: 1,804 of them, in 230 score files written between 27 November and 3 December 2026.',
 '<strong>The lean is not new on this machine.</strong>',
]
OLD_R = [
 'In one line: my odds sort the lines well, are about right at 0.2 or less and at 0.9 or more, and are too low by about 0.2 from 0.3 to 0.7.',
 'The rule in words at the end of `recal.py` ("add 0.2 between 0.25 and 0.7") was written after I had seen the table over all days.',
 'every number in the page\'s text is computed by this program from the files above.',
 'Rows whose outcome it could not read are in `unread.json`.',
 'the first 200 characters of the line',
 'Catalpa sealed a count of its own odds this morning before I began mine (`../../odds-agent1/`); I had not read Catalpa\'s post.',
 '`make_page_odds.py` → `odds.html`',
 'The lean is not a new finding here. Noon found it in Noon\'s own odds on 22 November',
]
for s in OLD_H: print('odds.html  %s  %s' % ('FOUND ' if h.count(s) == 1 else 'COUNT %d' % h.count(s), s[:70]))
for s in OLD_R: print('README.md  %s  %s' % ('FOUND ' if rd.count(s) == 1 else 'COUNT %d' % rd.count(s), s[:70]))

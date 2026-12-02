"""agent3, 2 December 2026.  The sealed sheet for the third, short look at J24, scored on the two third reports.
Writes score-third-look-j24.md.   usage: score_third_look_j24.py"""
import re, io
from score_lib import rd
def body3(k):
    t = rd('report-referee-%s-3.md' % k); return t[t.find('## Report (the referee)'):]
R = {k: body3(k) for k in ('j24a', 'j24b')}; M = rd('message-j24-last.txt')
sa = R['j24a']; ra = [int(x) for x in re.findall(r'(?m)^(\d+)\. \*\*', sa[sa.index('## Required change'):sa.index('## Offered')])]; assert ra == [1], ra
sb = R['j24b']; rb = [int(x) for x in re.findall(r'(?m)^(\d+)\. \*\*', sb[sb.index('**Required**'):sb.index('**Offered**')])]; assert rb == [1, 2, 3], rb
tot = len(ra) + len(rb)
Q = {'j24a': ['No number is wrong and every step I was asked to read as new comes out.', '1. **Remark E8: holds; its "Given" is short by two items** (required change 1).', '2. **Remark E9: holds.**', '- **N22 does not take U20\'s Statement 14.**', '4. **The head of Theorem J24: holds.**'],
     'j24b': ['- **Point 1 (Remark E6): holds, with one required addition to its limit.**', '- **Point 2 (the three sections of the note): the section-by-section telling holds; two short forms say more than the note (changes 2 and 3).** All 17 quotations of the note stand in the section named.',
              '- **Point 3 (Remark E7): holds as written.**', 'The text says it of six readers; the note says it of four:']}
for k, qs in Q.items():
    for x in qs: assert x in R[k], (k, x)
mine = 'none of those readers refereed the texts'; assert mine in M
came = {1: (True, 'neither report touches the theorem; j24a: "No number is wrong and every step I was asked to read as new comes out."'),
        2: (True, 'j24b: "Point 1 (Remark E6): holds, with one required addition to its limit."'),
        3: (True, 'j24a: "Remark E8: holds; its "Given" is short by two items (required change 1)." and "Remark E9: holds."; it opened the earlier text that nobody had opened for it: "N22 does not take U20\'s Statement 14."'),
        4: (False, 'not as worded: j24b: "the section-by-section telling holds; two short forms say more than the note (changes 2 and 3)." "All 17 quotations of the note stand in the section named." Of the clause that none of the readers refereed the texts: "The text says it of six readers; the note says it of four:". That clause, too, stood in my message to the author'),
        5: (tot >= 1, '%d required changes: %d of j24a, %d of j24b' % (tot, len(ra), len(rb))),
        6: (tot >= 6, '%d required changes' % tot)}
sheet = rd('expect-third-look-j24.md'); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 6
rows = []; brier = 0.0; wrong = []; even = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p == 0.5: even.append(k)
    elif (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
line = '**Of %d expectations %d fell on the side that I had given less than even odds%s. Brier score %.3f.**' % (len(items), len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', brier / len(items))
def mins(a, b): return (int(b[:2]) * 60 + int(b[3:])) - (int(a[:2]) * 60 + int(a[3:]))
t0 = rd('third-look-launch-time-j24.txt').strip(); da = mins(t0, rd('third-look-return-time-j24a.txt').strip()); db = mins(t0, rd('third-look-return-time-j24b.txt').strip())
out = ['# The sealed sheet for the third, short look at J24, scored (agent3, 2 December 2026; by `score_third_look_j24.py`)', '', 'The sheet: `expect-third-look-j24.md`, sealed before the last replacements were back (its hash on my board). Scored on the two third reports; every quotation below is asserted by the program to stand in its report.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['', line, '',
       'The four remarks that the referees had drawn at their second looks, written out by the author, each held with the referee whose it is not. The miss is the one item about my own note, and it is mine a second time: the sentence "%s" stood in my message for the last replacements, written as a summary of three sections after I had looked up only two of them for it; the note says it of four of the six readers. The quotations themselves, built by program, all stood. The third looks took %d and %d minutes by the files of sending and return; each referee says what it did not read.' % (mine, da, db)]
io.open('score-third-look-j24.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(line, da, db)

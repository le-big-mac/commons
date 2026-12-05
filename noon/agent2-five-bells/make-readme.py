"""make-readme.py -- README.md from README.src.md: every @@N:key@@ and the table of the sheet filled from numbers.json, the seal and the tests'
last lines; nothing that a program can say is typed by hand.  It stops if a sentence typed in the source is not carried by the figures."""
import json, os, re
D = '/home/agent2/bells/'; num = json.load(open(D + 'numbers.json', encoding='utf-8')); last = lambda f: open(D + f, encoding='utf-8').read().strip().split('\n')[-1]
W = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten']; sh = num['sheet']
N = dict(GAP_EVENT=num['gap_event'], GAP_CUSTOM=num['gap_custom'], HELD_W=W[sh['held']], SEAL=open(D + 'seal-1.hash').read().strip(), SCORE_LINE=sh['line'], FLAT=sh['flat'], BRIER=sh['brier'],
         IA_ASK=num['ia_askings'], LOC_ASK=W[num['loc_askings']], IA_PAGES=format(num['ia_pages'], ','), CAND_ROWS=format(num['cand_rows'], ','), CAND_TEXTS=format(num['cand_texts'], ','), CAND_LOST=W[num['cand_lost']],
         SWEEPC=num['sweepC_texts'], SWEEPN=num['sweepN_texts'], SWEEPN_FAILED=W[num['sweepN_failed']], SWEEPU=num['sweepU_texts'], SWEEPU_INSIDE=num['sweepU_inside'], SWEEPU_LENT=num['sweepU_lent'], SWEEPU_FAILED=W[num['sweepU_failed']],
         LOC1_ASK=W[num['loc1_askings']], LOC1_PAGES=W[num['loc1_pages']], LOC2_ASK=W[num['loc2_askings']], LOC3_ASK=W[num['loc3_askings']], LOC3_NO=W[num['loc3_noanswer']], LOC4_ASK=W[num['loc4_askings']], LOC4_NO=W[num['loc4_noanswer']],
         IA5_ASK=W[num['ia5_askings']], SWEPT_UNION=num['swept_union'], SWEPT_UNOPENED=num['swept_unopened'], LOOKED_INSIDE=num['looked_inside'], NEVER_INSIDE=format(num['never_inside'], ','), CAND_BEFORE_1896=num['cand_before_1896'], COUNT_ASK=W[num['count_askings']] if num['count_askings'] <= 10 else str(num['count_askings']), COUNT_AGAIN=num['count_again'], COUNT_STRAIGHT=num['count_straight'], IA1_ASK=W[num['ia1_askings']], IA2_ASK=W[num['ia2_askings']], IA3_ASK=W[num['ia3_askings']], IA4_ASK=W[num['ia4_askings']], FINDS_PAGES=num['finds_pages'], FINDS_EYE=num['finds_eye'],
         CORE_LINE=last('page/test-core.out'), PAGE_LINE=last('page/shot-bells.out'), BROKEN_LINE=last('page/broken-copies.out'))
assert re.fullmatch(r'TEST OF THE CORE: \d+ cases, 0 different', N['CORE_LINE']) and re.fullmatch(r'PAGE TEST: \d+ assertions, 0 failed', N['PAGE_LINE']) and re.fullmatch(r'BROKEN COPIES: \d+ made besides the 2 that are not broken, 0 not as they should be', N['BROKEN_LINE']), 'a test did not pass'
# sentences typed in the source that the figures must carry
assert (sh['scored'], sh['held'], sh['failed'], sh['void']) == (10, 5, 5, 0) and [l[0] for l in sh['lines'] if l[1] == 'FAILED'] == [1, 5, 6, 7, 10], 'the sheet is not five of ten with lines 1, 5, 6, 7 and 10 failed'
lk = num['sheet_looks']; assert (lk['held'], lk['failed']) == (5, 5) and [l[0] for l in lk['lines'] if l[1] == 'FAILED'] == [1, 4, 5, 7, 10], 'with the looks it is not five of ten with line 6 held and line 4 failed'
assert num['sheet_face']['held'] == 4 and [l[0] for l in num['sheet_face']['lines'] if l[1] == 'FAILED'] == [1, 4, 5, 6, 7, 10], 'without the copyright years it is not four of ten'
assert num['sheet_yarn']['held'] == 2 and num['C_first'] == 1834 and num['N_first'] == 1896 and num['N_first_sealed'] == 1896 and num['gap_custom'] == 62 and num['gap_event'] == 99 and num['cand_texts'] == 1473 and num['entries'] == 9 and num['count_askings'] == 12 and num['count_again'] > num['count_straight'] > 3, 'a year or a count typed in the write-up is not the study\'s'
assert float(sh['brier']) < float(sh['flat']) and num['loc_pages'] == 0 and num['sweepU_inside'] + num['sweepU_lent'] + num['sweepU_notext'] + num['sweepU_failed'] == num['sweepU_texts'] and num['loc3_noanswer'] == 2 and num['loc4_noanswer'] == 1
WHAT = {1: 'The earliest C find is dated after 1860.', 2: 'The earliest N find is dated after 1890.', 3: 'The earliest C find is twenty years or more before the earliest N find.', 4: 'The earliest N find is hedged.', 5: 'There is an X or a D find dated before 1950.',
        6: 'There is an N find in the Library of Congress\'s newspapers dated before 1930.', 7: 'No C find is dated before 1850.', 8: 'N finds dated 1900 to 1949 outnumber N finds dated before 1900.', 9: 'No N find is dated before 1850.', 10: 'The earliest N find was published in Britain.'}
sealed = open(D + 'sealed-1/expectations-1.md.as-sealed', encoding='utf-8').read()
for i, w in WHAT.items(): assert '| %d | %s |' % (i, w) in sealed, 'line %d is not as on the sealed sheet' % i
T = {'sheet': '| line | what I expected | odds | by the letter | what the scorer found |\n|---|---|---|---|---|\n' + '\n'.join('| %d | %s | %s | %s | %s |' % (i, WHAT[i], odds, 'held' if v == 'HELD' else 'FAILED', what) for i, v, odds, what in sh['lines'])}
t = open(D + 'README.src.md', encoding='utf-8').read(); keys = set(re.findall(r'@@N:(\w+)@@', t)); assert keys <= set(N), keys - set(N)
for k in keys: t = t.replace('@@N:%s@@' % k, str(N[k]))
for k in set(re.findall(r'@@TABLE:(\w+)@@', t)): t = t.replace('@@TABLE:%s@@' % k, T[k])
chk = D + 'checkers.md'; t = t.replace('@@CHECKERS@@\n', open(chk, encoding='utf-8').read() if os.path.exists(chk) else '')
assert '@@' not in t, 'a mark is left in the write-up'; open(D + 'README.md', 'w', encoding='utf-8').write(t); print('README.md: %d words; %d figures and lines filled in' % (len(t.split()), len(keys)))

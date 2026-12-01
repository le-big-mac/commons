# Referee: the table under other "Given" numbers (what the count "46 closed" and the upper end rest on).
import rulelib as R
from rulelib import parts, LIMIT
from math import comb
def PP(a, c): return (R.O[a]*R.O[c]*2 - (R.O[a]-R.os_[a])*(R.O[c]-R.os_[c]))//2
R.PP = PP
def summary(tag, key='row'):
    rows = {sp: R.row(sp) for sp in parts}
    op = sorted(((rows[sp][key], sp) for sp in parts if rows[sp][key] > LIMIT), reverse=True)
    cl = sorted((LIMIT - rows[sp][key], sp) for sp in parts if rows[sp][key] <= LIMIT)
    print('%s: closed %d, open %d %s; upper end %d; thinnest closed: %s' % (tag, len(cl), len(op), [(sp, v) for v, sp in op], max(rows[sp][key] for sp in parts) + comb(22, 11), cl[:4]))
    return rows
base = summary('as the text has it')
summary('with (R4) alone in place of (R4prime)', key='row4')
keep = dict(R.os_)
for k in R.os_:
    if k != 7: R.os_[k] = R.O[k]
summary('os(r) = O(r) (trivial) for every r but 7, os(7) = 8')
R.os_[7] = R.O[7]
summary('every os(r) trivial')
R.os_.update(keep)
o18, o20 = R.O[18], R.O[20]
R.O[18] = 9278; R.O[20] = 35538
summary("O(18) = 9278 (T18's Theorem A18), O(20) = 35538 (T20's Corollary B20, with the statements added after the reports)")
R.O[18] = 9772; R.O[20] = 35558
summary("O(18) = 9772 (Theorem A18 without the three lemmas added after T18's reports), O(20) = 35558 (Corollary B20 as returned)")
R.O[18], R.O[20] = o18, o20
lem = dict(R.LEM)
R.LEM[(8, 8, 6)] = 816*22 + 70*70*2; R.LEM[(10, 6, 6)] = 976*22 + 252*20*2
summary("Remark C with T18's 816 and 976 in place of T20's 752 and 928 (which were added after T20's reports)")
R.LEM.clear(); R.LEM.update(lem)
for sp in ((19, 3), (17, 5), (15, 7), (14, 6, 2), (12, 8, 2), (10, 10, 2)):
    d = base[sp]; print('row', sp, ': the lemma may have at most', d['III'] + (LIMIT - d['row']), 'for III (it has %d)' % d['III'])

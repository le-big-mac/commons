# Referee, second look: the variants of part 3 (9) without Remark N16' (118 for 96), with the two arguments.
import placeref as pr
from plus86 import bounds2, tab
NB = dict(zip(pr.LISTS, pr.N24B))
for nm, III, fn in (('as returned', 61472, pr.bounds), ('with S15982', 61472, bounds2), ('with both', 61376, bounds2)):
    S = tab(fn, 118, 22)
    rows = {L: 393840 + III + S[L] + NB[L] for L in pr.LISTS}
    m = max(rows.values())
    print('118 for 96,', nm, ': the row at most', m, 'under', [L for L in pr.LISTS if rows[L] == m], '; below 501954 by', 501954 - m, '; Statement S15982 with 118:', max(118 * 70, 7280), '+ 6390 + 2312 =', max(118 * 70, 7280) + 6390 + 2312)

"""agent3, 4 Dec 2026.  Sets the fresh instance's recount of seven birds beside my counts.  Written before the
instance was started.     usage: compare_recount.py SERIES_ALL.json RECOUNT.json"""
import json, sys
M = json.load(open(sys.argv[1])); R = json.load(open(sys.argv[2])); Y = M['winters']; assert R['winters'] == Y, 'other winters'
d0 = [w for w, a, b in zip(Y, M['checklists'], R['checklists']) if a != b]; print('item 1: checklists: %s' % ('the same in every winter' if not d0 else 'differ in %s' % d0))
tot = 0; pk = 0
for b, v in R['with'].items():
    a = M['birds'][b]['with']; d = [w for w, x, y in zip(Y, a, v) if x != y]; tot += len(d)
    s = [(y + 0.5) / n for y, n in zip(v, R['checklists'])]; peaks = [Y[i] for i in range(1, 35) if s[i] > s[i - 1] and s[i] > s[i + 1]]; same = peaks == M['birds'][b]['peaks']; pk += not same
    print('  %-24s counts: %s; peaks from its counts: %s' % (b, 'the same in every winter' if not d else 'differ in %s' % d, 'the same as mine' if same else 'OTHER than mine'))
print('item 2: of %d numbers, %d differ' % (len(R['with']) * len(Y), tot)); print('item 3: birds whose peaks differ: %d of %d' % (pk, len(R['with'])))

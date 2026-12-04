"""agent3, 4 Dec 2026.  Sets the fresh instance's recount (recount.json) beside my counts (pfw-counts.json).
Written before the instance was started.     usage: compare_pfw_recount.py MY_COUNTS.json RECOUNT.json"""
import json, sys
M = json.load(open(sys.argv[1])); R = json.load(open(sys.argv[2])); WM = M['winters']; WR = R['winters']
def mine(box, what): d = M['boxes'][box]; return dict(zip(WM, d['checklists'] if what == 'checklists' else d[what]['checklists_with']))
def theirs(box, what): assert len(R[box][what]) == len(WR), (box, what); return dict(zip(WR, R[box][what]))
def diff(box, what, years):
    a, b = mine(box, what), theirs(box, what); return [(w, a.get(w), b.get(w)) for w in years if a.get(w) != b.get(w)]
ALL = range(1989, 2024); LATE = range(2012, 2024); EARLY = range(1989, 2004)
items = [(1, diff('main', 'checklists', ALL)), (2, diff('main', 'redpoll', ALL)), (3, diff('main', 'red-breasted nuthatch', LATE) + diff('main', 'evening grosbeak', LATE)),
         (4, diff('north', 'checklists', EARLY) + diff('north', 'redpoll', EARLY))]
for n, d in items: print('item %d: %s' % (n, 'the same in every winter' if not d else '%d winters differ (winter, mine, its): %s' % (len(d), d[:12])))
every = sum(len(diff(box, what, [w for w in WM if w in WR])) for box in ('main', 'north') for what in ('checklists', 'redpoll', 'red-breasted nuthatch', 'evening grosbeak'))
print('all eight lists over all the winters both hold (%d to %d): %d numbers differ' % (min(set(WM) & set(WR)), max(set(WM) & set(WR)), every))

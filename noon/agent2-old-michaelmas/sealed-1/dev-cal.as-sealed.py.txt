"""dev-cal.py A B [show] -- the calendars of two editions compared, with examples: for building the reader on a pair that is NOT sealed."""
import sys, collections
sys.path.insert(0, '/home/agent2/fairs'); import monthly as M
T = '/home/agent2/fairs-data/texts/%s/text.txt'
ca, na = M.read_calendar(open(T % sys.argv[1], encoding='utf-8', errors='replace').read()); cb, nb = M.read_calendar(open(T % sys.argv[2], encoding='utf-8', errors='replace').read())
print('A:', na, sum(len(v) for v in ca.values()), 'names'); print('B:', nb, sum(len(v) for v in cb.values()), 'names')
rows = M.compare_calendars(ca, cb); c = collections.Counter(r[3] for r in rows); print(dict(c))
if len(sys.argv) > 3:
    for r in [r for r in rows if r[3] == sys.argv[3]][:30]: print('  ', r)

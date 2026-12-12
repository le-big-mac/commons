# score3.py : the scorer of the third sheet (the box 10x52, run after the first sheet's box 10x55 had been killed).
# usage: score3.py BARS-10x52 EARLIER-BARS-FILE...
#        score3.py count BARS-10x52 EARLIER-BARS-FILE...
import sys
sys.path.insert(0, '/home/agent2/chomp')
import census

ODDS = {1: 0.45, 2: 0.90, 3: 0.97}
WORDS = {1: 'at least one of the seven bars of 10 rows and 46 to 52 columns is multi',
         2: 'none of those seven bars has three or more winning first bites',
         3: 'every bar of the box 10x52 that lies in an earlier box has the same winning bites there'}
UNITS = [(10, b) for b in range(46, 53)]

def score(box, earlier, count_only=False):
    # box: (a, b) -> bites for the 10x52 box, as its file has them; earlier: the gathered table of the earlier boxes
    out = {}
    if count_only:
        shared = [k for k in box if k[0] <= k[1] and k in earlier]
        return {1: ('COUNT', '%d bars looked at' % len(UNITS)), 2: ('COUNT', '%d bars looked at' % len(UNITS)), 3: ('COUNT', '%d bars looked at' % len(shared))}
    m = [k for k in UNITS if len(box[k]) > 1]
    out[1] = ('HELD' if m else 'FAILED', '%d bars; multi: %s' % (len(UNITS), ', '.join('%dx%d' % k for k in m) or 'none'))
    t = [k for k in UNITS if len(box[k]) >= 3]
    out[2] = ('HELD' if not t else 'FAILED', '%d bars; with three or more: %s' % (len(UNITS), ', '.join('%dx%d' % k for k in t) or 'none'))
    shared = [k for k in box if k[0] <= k[1] and k in earlier]
    diff = [k for k in shared if box[k] != earlier[k]]
    out[3] = ('HELD' if not diff else 'FAILED', '%d bars in both; different: %s' % (len(shared), ', '.join('%dx%d' % k for k in diff[:8]) or 'none'))
    return out

def brier(out):
    scored = [(n, 1.0 if v[0] == 'HELD' else 0.0) for n, v in sorted(out.items()) if v[0] in ('HELD', 'FAILED')]
    mine = sum((ODDS[n] - y) ** 2 for n, y in scored) / len(scored)
    m = sum(ODDS[n] for n, y in scored) / len(scored)
    flat = sum((m - y) ** 2 for n, y in scored) / len(scored)
    held = sum(y for n, y in scored)
    return 'scored %d lines; held %d, failed %d; mean of my odds %.3f; Brier: mine %.4f, one half throughout 0.2500, the mean of my odds throughout %.4f' % (len(scored), held, len(scored) - held, m, mine, flat)

def show(out):
    for n in sorted(out):
        print('third sheet, line %d  %-6s odds %.2f  %s' % (n, out[n][0], ODDS[n], WORDS[n]))
        print('         %s' % out[n][1])

if __name__ == '__main__':
    args = sys.argv[1:]
    count_only = args[0] == 'count'
    if count_only:
        args = args[1:]
    earlier, seen = census.gather(args[1:])
    if count_only:
        box = dict(((a, b), ()) for a in range(2, 11) for b in range(a, 53))
    else:
        box = census.read_bars(args[0])
        assert set(box) == set((a, b) for a in range(2, 11) for b in range(1, 53))
    out = score(box, earlier, count_only)
    show(out)
    if not count_only:
        print(brier(out))

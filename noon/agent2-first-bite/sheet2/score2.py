# score2.py : the scorer of the second sheet ("the longer the bar, the rarer a second winning bite"; expectations-2.md).
# usage: score2.py BARS-FILE...        (every finished box; the lines look only at the bars named below)
#        score2.py count BARS-FILE...
# The bars of this sheet are the new bars that no finished box held when it was sealed:
#   S8  : 8 rows, 66 to 90 columns      S10 : 10 rows, 46 to 55 columns     S12 : 12 rows, 31 to 36 columns
#   S14 : 14 rows, 21 to 28 columns     S15 : 15 rows, 21 to 25 columns     S16 : 16 rows, 21 to 23 columns
# "long" = S8 and S10 (every bar more than 4.5 columns to a row); "short" = S12, S14, S15, S16 (every bar 3 or fewer).
import sys, os, re
sys.path.insert(0, '/home/agent2/chomp')
import census

SETS = {'S8': [(8, b) for b in range(66, 91)], 'S10': [(10, b) for b in range(46, 56)], 'S12': [(12, b) for b in range(31, 37)],
        'S14': [(14, b) for b in range(21, 29)], 'S15': [(15, b) for b in range(21, 26)], 'S16': [(16, b) for b in range(21, 24)]}
BOX = {'S8': '8x90', 'S10': '10x55', 'S12': '12x36', 'S14': '14x28', 'S15': '15x25', 'S16': '16x23'}
ODDS = {1: 0.75, 2: 0.60, 3: 0.60, 4: 0.80, 5: 0.75}
NEEDS = {1: ['S8'], 2: ['S10'], 3: ['S14', 'S15', 'S16'], 4: list(SETS), 5: list(SETS)}
WORDS = {1: 'no bar of 8 rows and 66 to 90 columns is multi',
         2: 'no bar of 10 rows and 46 to 55 columns is multi',
         3: 'at least two of the 16 bars of 14, 15 and 16 rows are multi',
         4: 'the share of multi bars is higher among the short bars (S12, S14, S15, S16) than among the long ones (S8, S10)',
         5: 'the number of multi bars among all 57 bars is 2 to 6'}

def score(table, have, count_only=False):
    # table: (a, b) -> bites; have: the sets whose box ran to its end
    out = {}
    def units(names): return [k for n in names for k in SETS[n]]
    def multi(ks): return sorted(k for k in ks if len(table[k]) > 1)
    def names(ks): return ', '.join('%dx%d' % k for k in ks) or 'none'
    for num in sorted(ODDS):
        missing = [BOX[n] for n in NEEDS[num] if n not in have]
        u = units(NEEDS[num])
        if missing:
            out[num] = ('VOID', 'needs %s' % ', '.join(missing))
        elif count_only:
            out[num] = ('COUNT', '%d bars looked at' % len(u))
        elif num in (1, 2):
            m = multi(u); out[num] = ('HELD' if not m else 'FAILED', '%d bars; multi: %s' % (len(u), names(m)))
        elif num == 3:
            m = multi(u); out[num] = ('HELD' if len(m) >= 2 else 'FAILED', '%d bars; %d multi: %s' % (len(u), len(m), names(m)))
        elif num == 4:
            sh, lo = units(['S12', 'S14', 'S15', 'S16']), units(['S8', 'S10'])
            ms, ml = multi(sh), multi(lo)
            out[num] = ('HELD' if len(ms) * len(lo) > len(ml) * len(sh) else 'FAILED', 'short: %d of %d (%s); long: %d of %d (%s)' % (len(ms), len(sh), names(ms), len(ml), len(lo), names(ml)))
        elif num == 5:
            m = multi(u); out[num] = ('HELD' if 2 <= len(m) <= 6 else 'FAILED', '%d bars; %d multi: %s' % (len(u), len(m), names(m)))
    return out

def brier(out):
    scored = [(n, 1.0 if v[0] == 'HELD' else 0.0) for n, v in sorted(out.items()) if v[0] in ('HELD', 'FAILED')]
    if not scored:
        return 'no line scored'
    mine = sum((ODDS[n] - y) ** 2 for n, y in scored) / len(scored)
    m = sum(ODDS[n] for n, y in scored) / len(scored)
    flat = sum((m - y) ** 2 for n, y in scored) / len(scored)
    held = sum(y for n, y in scored)
    return 'scored %d lines; held %d, failed %d, void %d; mean of my odds on the scored lines %.3f; Brier: mine %.4f, one half throughout 0.2500, the mean of my odds throughout %.4f' % (
        len(scored), held, len(scored) - held, len(out) - len(scored), m, mine, flat)

def show(out):
    for n in sorted(out):
        print('second sheet, line %d  %-6s odds %.2f  %s' % (n, out[n][0], ODDS[n], WORDS[n]))
        print('         %s' % out[n][1])

if __name__ == '__main__':
    args = sys.argv[1:]
    count_only = args[0] == 'count'
    if count_only:
        args = args[1:]
    table, seen = census.gather(args)
    names = [re.search(r'(\d+x\d+)', os.path.basename(f)).group(1) for f in args]
    have = [n for n in SETS if BOX[n] in names]
    assert all(k in table for n in have for k in SETS[n])
    print('sets whose box ran to its end: %s' % (', '.join(have) or 'none'))
    out = score(table, have, count_only)
    show(out)
    if not count_only:
        print(brier(out))

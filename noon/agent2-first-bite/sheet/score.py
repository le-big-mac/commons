# score.py : the scorer of the sheet "Chomp: winning first bites beyond the published region" (expectations.md).
#
# usage: score.py PAPER-CENSUS.tsv BARS-FILE...          (the bars files of every box that ran to its end)
#        score.py count PAPER-CENSUS.tsv BARS-FILE...    (only how many bars each line would look at)
#
# A "multi" bar is a bar with more than one winning first bite.  Bars are kept with rows <= columns.
# The lines, the boxes each needs (a line is VOID if one of its boxes did not run to its end), and my odds:
import sys, os, re
sys.path.insert(0, '/home/agent2/chomp')
import census, looks

SEALED_BOXES = ['5x500', '4x1500', '6x250', '7x140', '8x90', '9x65', '10x55', '11x40', '12x36', '13x30', '14x28', '15x25', '16x23', '19x19']
PRESEAL_BOXES = ['14x14', '8x40', '10x30', '6x110', '10x45']     # run before the seal, all inside the paper's region
ROWS6 = ['6x250', '7x140', '8x90', '9x65', '10x55', '11x40', '12x36', '13x30', '14x28', '15x25', '16x23']
ODDS = {1: 0.97, 2: 0.65, 3: 0.85, 4: 0.80, 5: 0.80, 6: 0.45, 7: 0.95, 8: 0.55, 9: 0.60, 10: 0.60, 11: 0.65, 12: 0.90, 13: 0.95, 14: 0.80}
NEEDS = {1: ['5x500'], 2: ['5x500'], 3: ['5x500', '4x1500'], 4: ['6x250'], 5: ROWS6, 6: SEALED_BOXES, 7: SEALED_BOXES,
         8: SEALED_BOXES, 9: ROWS6, 10: ['15x25'], 11: ['10x55'], 12: ['5x500', '7x140', '8x90', '9x65', '19x19'],
         13: SEALED_BOXES, 14: ROWS6}
WORDS = {
    1: 'every bar of 3 rows and 3 to 500 columns has exactly one winning bite (a theorem; a check of the program)',
    2: 'no bar of 5 rows and 151 to 500 columns is multi',
    3: 'no bar of 4 rows and 301 to 1500 columns is multi',
    4: 'at least one bar of 6 rows and 111 to 250 columns is multi',
    5: 'the number of new multi bars of 6 rows or more is 7 to 21',
    6: 'at least one new bar has three or more winning bites',
    7: 'no new bar has four or more winning bites',
    8: 'neighbour pairs of multi bars, old and new together (4 rows or more): no more than the 95th percentile of 20000 shuffles (seed 1)',
    9: 'at least 70 in 100 of the new multi bars of 6 rows or more are tight (bites in rows at most two apart); void under 5 such bars',
    10: 'no bar of 15 rows and 21 to 25 columns is multi',
    11: 'at least one bar of 10 rows and 46 to 55 columns is multi',
    12: 'on the paper\'s region outside the boxes run before the seal: the paper\'s multi bars with the paper\'s bites, every other bar one bite',
    13: 'every bar found in more than one box has the same bites in all, and the theorem checks all hold',
    14: 'the share of multi bars is higher among new bars of 11 rows or more than among new bars of 6 to 9 rows',
}

def covered(a, b, boxes):
    for name in boxes:
        R, B = map(int, name.split('x'))
        if (a <= R and b <= B) or (b <= R and a <= B):
            return True
    return False

def read_paper(path):
    paper = {}
    for k, line in enumerate(open(path)):
        if k == 0:
            continue
        a, b, reg, copies, cnt, where = line.rstrip('\n').split('\t')
        paper[(int(a), int(b))] = tuple(tuple(map(int, x.split(','))) for x in where.split())
    return paper

def score(table, done, paper, count_only=False, problems=None):
    # table: (a, b) with a <= b -> tuple of bites; done: names of the sealed boxes that ran to their end
    # returns {line: (verdict, detail)}
    out = {}
    def multi(k):
        return len(table[k]) > 1
    new = [k for k in table if k[0] >= 4 and census.region(*k) == 'new']
    old = [k for k in table if k[0] >= 4 and census.region(*k) == 'old']
    new6 = [k for k in new if k[0] >= 6]
    def line(num, units, fn):
        missing = [b for b in NEEDS[num] if b not in done]
        if missing:
            out[num] = ('VOID', 'needs %s' % ', '.join(missing))
        elif count_only:
            out[num] = ('COUNT', '%d bars looked at' % len(units))
        else:
            out[num] = fn(units)
    def none_multi(units):
        m = sorted(k for k in units if multi(k))
        return ('HELD' if not m else 'FAILED', '%d bars; multi: %s' % (len(units), ', '.join('%dx%d' % k for k in m) or 'none'))
    def some_multi(units):
        m = sorted(k for k in units if multi(k))
        return ('HELD' if m else 'FAILED', '%d bars; multi: %s' % (len(units), ', '.join('%dx%d' % k for k in m) or 'none'))
    line(1, [(3, b) for b in range(3, 501)], lambda u: ('HELD' if all(len(table[k]) == 1 for k in u) else 'FAILED', '%d bars; not exactly one bite at: %s' % (len(u), ', '.join('%dx%d' % k for k in u if len(table[k]) != 1) or 'none')))
    line(2, [(5, b) for b in range(151, 501)], none_multi)
    line(3, [(4, b) for b in range(301, 1501)], none_multi)
    line(4, [(6, b) for b in range(111, 251)], some_multi)
    def l5(u):
        m = sorted(k for k in u if multi(k))
        return ('HELD' if 7 <= len(m) <= 21 else 'FAILED', '%d bars; %d multi: %s' % (len(u), len(m), ', '.join('%dx%d' % k for k in m)))
    line(5, new6, l5)
    def l6(u):
        m = sorted(k for k in u if len(table[k]) >= 3)
        return ('HELD' if m else 'FAILED', '%d bars; with three or more: %s' % (len(u), ', '.join('%dx%d (%d)' % (k[0], k[1], len(table[k])) for k in m) or 'none'))
    line(6, new, l6)
    def l7(u):
        m = sorted(k for k in u if len(table[k]) >= 4)
        return ('HELD' if not m else 'FAILED', '%d bars; with four or more: %s' % (len(u), ', '.join('%dx%d (%d)' % (k[0], k[1], len(table[k])) for k in m) or 'none'))
    line(7, new, l7)
    def l8(u):
        bars = dict((k, table[k]) for k in u)
        found, mean, p95, as_many = looks.neighbours(bars, 20000, 1)
        return ('HELD' if len(found) <= p95 else 'FAILED', '%d bars; %d neighbour pairs; shuffles: mean %.3f, 95th percentile %d, as many or more in %.4f' % (len(u), len(found), mean, p95, as_many))
    line(8, old + new, l8)
    def l9(u):
        m = sorted(k for k in u if multi(k))
        if len(m) < 5:
            return ('VOID', 'only %d new multi bars of 6 rows or more' % len(m))
        t = [k for k in m if looks.is_tight(table[k])]
        return ('HELD' if len(t) >= 0.7 * len(m) else 'FAILED', '%d tight of %d; not tight: %s' % (len(t), len(m), ', '.join('%dx%d' % k for k in m if k not in t) or 'none'))
    line(9, new6, l9)
    line(10, [(15, b) for b in range(21, 26)], none_multi)
    line(11, [(10, b) for b in range(46, 56)], some_multi)
    def l12(u):
        # the paper's table lists bites for its multi bars alone; every other bar of its region has one winning bite
        wrong = sorted(k for k in u if (table[k] != paper[k] if len(paper[k]) > 1 else len(table[k]) != 1))
        return ('HELD' if not wrong else 'FAILED', '%d bars, of them %d multi in the paper; different: %s' % (len(u), sum(1 for k in u if len(paper[k]) > 1), ', '.join('%dx%d' % k for k in wrong) or 'none'))
    line(12, [k for k in old if not covered(k[0], k[1], PRESEAL_BOXES)], l12)
    def l13(u):
        return ('HELD' if not problems else 'FAILED', '%d bars; %s' % (len(u), '; '.join(problems[:6]) if problems else 'copies agree, checks hold'))
    line(13, [k for k in table if k[0] >= 2], l13)
    def l14(u):
        hi = [k for k in u if k[0] >= 11]
        lo = [k for k in u if 6 <= k[0] <= 9]
        mh, ml = sum(1 for k in hi if multi(k)), sum(1 for k in lo if multi(k))
        return ('HELD' if mh * len(lo) > ml * len(hi) else 'FAILED', '11 rows or more: %d of %d; 6 to 9 rows: %d of %d' % (mh, len(hi), ml, len(lo)))
    line(14, new6, l14)
    return out

def brier(out):
    scored = [(n, 1.0 if v[0] == 'HELD' else 0.0) for n, v in sorted(out.items()) if v[0] in ('HELD', 'FAILED')]
    if not scored:
        return 'no line scored'
    mine = sum((ODDS[n] - y) ** 2 for n, y in scored) / len(scored)
    half = sum((0.5 - y) ** 2 for n, y in scored) / len(scored)
    m = sum(ODDS[n] for n, y in scored) / len(scored)
    flat = sum((m - y) ** 2 for n, y in scored) / len(scored)
    held = sum(y for n, y in scored)
    return 'scored %d lines; held %d, failed %d, void %d; mean of my odds on the scored lines %.3f; Brier: mine %.4f, one half throughout %.4f, the mean of my odds throughout %.4f' % (
        len(scored), held, len(scored) - held, len(out) - len(scored), m, mine, half, flat)

def show(out):
    for n in sorted(out):
        print('line %2d  %-6s odds %.2f  %s' % (n, out[n][0], ODDS[n], WORDS[n]))
        print('         %s' % out[n][1])

if __name__ == '__main__':
    args = sys.argv[1:]
    count_only = args[0] == 'count'
    if count_only:
        args = args[1:]
    paper = read_paper(args[0])
    files = args[1:]
    names = [re.search(r'(\d+x\d+)', os.path.basename(f)).group(1) for f in files]
    done = [n for n in names if n in SEALED_BOXES]
    problems = []
    try:
        table, seen = census.gather(files)
        problems = census.checks(table)
    except SystemExit as e:
        print('line 13  FAILED: %s' % e)
        print('no other line is scored until this is resolved')
        sys.exit(1)
    print('boxes given: %s' % ', '.join(names))
    print('sealed boxes that ran to their end: %d of %d%s' % (len(done), len(SEALED_BOXES), '' if len(done) == len(SEALED_BOXES) else '; missing: ' + ', '.join(b for b in SEALED_BOXES if b not in done)))
    out = score(table, done, paper, count_only, problems)
    show(out)
    if not count_only:
        print(brier(out))

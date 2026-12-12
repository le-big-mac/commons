# census.py : gather the solver's "bars" files into one table of bars and their winning first bites.
#
# usage: census.py OUT.tsv BARS-FILE...
#   each BARS-FILE holds lines "a b count : i,j i,j ..." (a rows, b columns; bite at row i, column j)
# A bar is kept once, with its shorter side as its rows (a <= b); a bar found as "b rows by a columns"
# is turned over (a bite i,j becomes j,i).  Every copy of a bar, from any file, turned or not, must give
# the same bites; the program stops if two disagree.
#
# The regions (for a <= b):
#   proved : a = 2 or 3 (one winning bite, proved: Schuh/Gale for two rows, Sheiner 2026 for three); a = 1 left out
#   old    : the region of Padhi's census (arXiv 2608.11290, section 4.5):
#            b <= 19;  a = 4, b <= 300;  a = 5, b <= 150;  a = 6 or 7, b <= 110;  a = 8, b <= 60;  a = 9, b <= 55;  a = 10, b <= 45
#   grey   : b = 20 with 11 rows or more: the read-me of the paper's repository says "Squares through 20 have a unique
#            winning move"; if that was a solve of the 20 by 20 box, this column was searched too.  Reported, never scored.
#   new    : everything else that the files hold
import sys, re, os

def region(a, b):
    assert 1 <= a <= b
    if a == 1:
        return 'single-row'
    if a in (2, 3):
        return 'proved'
    if b <= 19:
        return 'old'
    if a == 4 and b <= 300:
        return 'old'
    if a == 5 and b <= 150:
        return 'old'
    if a in (6, 7) and b <= 110:
        return 'old'
    if a == 8 and b <= 60:
        return 'old'
    if a == 9 and b <= 55:
        return 'old'
    if a == 10 and b <= 45:
        return 'old'
    if b == 20:
        return 'grey'
    return 'new'

def read_bars(path):
    bars = {}
    for line in open(path):
        if not line.strip() or line[0] in '#P':
            continue
        head, _, tail = line.partition(':')
        a, b, cnt = map(int, head.split())
        cells = tuple(sorted(tuple(map(int, x.split(','))) for x in tail.split()))
        assert len(cells) == cnt, (path, line)
        assert (a, b) not in bars
        bars[(a, b)] = cells
    return bars

def gather(paths):
    table = {}       # (a, b) with a <= b -> bites
    seen = {}        # (a, b) -> number of copies
    for path in paths:
        bars = read_bars(path)
        m = re.search(r'(\d+)x(\d+)', os.path.basename(path))
        R, B = int(m.group(1)), int(m.group(2))
        assert set(bars) == set((a, b) for a in range(2, R + 1) for b in range(1, B + 1)), path
        for (a, b), cells in bars.items():
            if a <= b:
                key, val = (a, b), cells
            else:
                key, val = (b, a), tuple(sorted((j, i) for i, j in cells))
            if key in table:
                if table[key] != val:
                    sys.exit('TWO COPIES DISAGREE at %s: %s and %s (file %s)' % (key, table[key], val, path))
            else:
                table[key] = val
            seen[key] = seen.get(key, 0) + 1
    return table, seen

def checks(table):
    # what must hold by theorems; returns a list of failures
    bad = []
    for (a, b), cells in table.items():
        if a == 1:
            continue
        if len(cells) < 1:
            bad.append('no winning bite at %dx%d' % (a, b))
        rows = [i for i, j in cells]
        cols = [j for i, j in cells]
        if any(i < 2 for i in rows) or any(j < 2 for j in cols):
            bad.append('a bite in the first row or column at %dx%d' % (a, b))
        if any(not (rows[k] < rows[k + 1] and cols[k] > cols[k + 1]) for k in range(len(cells) - 1)):
            bad.append('not a staircase at %dx%d' % (a, b))
        if ((2, 2) in cells) != (a == b):
            bad.append('the corner bite 2,2 at %dx%d' % (a, b))
        if a == b and len(cells) % 2 == 0:
            bad.append('an even number of bites on the square %dx%d' % (a, b))
    return bad

if __name__ == '__main__':
    out = sys.argv[1]
    table, seen = gather(sys.argv[2:])
    bad = checks(table)
    with open(out, 'w') as f:
        f.write('rows\tcolumns\tregion\tcopies\tbites\twhere\n')
        for (a, b) in sorted(table):
            if a == 1:
                continue
            f.write('%d\t%d\t%s\t%d\t%d\t%s\n' % (a, b, region(a, b), seen[(a, b)], len(table[(a, b)]), ' '.join('%d,%d' % c for c in table[(a, b)])))
    n = sum(1 for k in table if k[0] > 1)
    print('files: %d; bars (rows <= columns, two rows or more): %d; of them found in more than one copy: %d' % (len(sys.argv) - 2, n, sum(1 for k, v in seen.items() if v > 1 and k[0] > 1)))
    for reg in ('proved', 'old', 'grey', 'new'):
        ks = [k for k in table if k[0] > 1 and region(*k) == reg]
        multi = sorted(k for k in ks if len(table[k]) > 1)
        print('%-6s: %5d bars, %3d with more than one winning bite' % (reg, len(ks), len(multi)))
    print('what the theorems ask (a bite at least; none in the first row or column; a staircase; the corner bite on squares alone; squares odd): %s' % ('all hold' if not bad else '%d FAILURES: %s' % (len(bad), '; '.join(bad[:10]))))

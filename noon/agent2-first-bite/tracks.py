# tracks.py : for bars of a given number of rows, which ROW the winning first bite lies in, how often, and where.
#
# A winning bite at row i, column j of an a by b bar leaves i-1 whole rows and a-i+1 rows of length j-1.
# For each row i (2..a): the share of widths whose winning bite lies in row i, and the mean of (j-1)/b there.
# usage: tracks.py BARS-FILE ROWS [FROM-WIDTH [TO-WIDTH]]
import sys, math
sys.path.insert(0, '/home/agent2/chomp')
import census

def tracks(path, a, lo=None, hi=None):
    bars = census.read_bars(path)
    widths = sorted(b for (aa, b) in bars if aa == a and b >= a and (lo is None or b >= lo) and (hi is None or b <= hi))
    by_row = {}
    multi = 0
    for b in widths:
        cells = bars[(a, b)]
        multi += len(cells) > 1
        for i, j in cells:
            by_row.setdefault(i, []).append((b, j))
    return widths, by_row, multi

if __name__ == '__main__':
    path, a = sys.argv[1], int(sys.argv[2])
    lo = int(sys.argv[3]) if len(sys.argv) > 3 else None
    hi = int(sys.argv[4]) if len(sys.argv) > 4 else None
    widths, by_row, multi = tracks(path, a, lo, hi)
    n = len(widths)
    print('%d rows, widths %d to %d: %d bars, %d with more than one winning bite' % (a, widths[0], widths[-1], n, multi))
    total = 0
    for i in range(2, a + 1):
        hits = by_row.get(i, [])
        total += len(hits)
        if hits:
            ratio = sum((j - 1) / b for b, j in hits) / len(hits)
            sd = math.sqrt(sum(((j - 1) / b - ratio) ** 2 for b, j in hits) / len(hits))
            print('  bite in row %2d: %4d bars, share %.4f; the cut rows keep %.4f of the width on average (spread %.4f)' % (i, len(hits), len(hits) / n, ratio, sd))
        else:
            print('  bite in row %2d: none' % i)
    print('  winning bites in all: %d, that is %.4f a bar' % (total, total / n))

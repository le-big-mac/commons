# lost-positions.py : a check of whole boxes against the published census's own log.
# Padhi's repository keeps a log of its campaign (chomp_results.log) that gives, for each box it solved, the number of
# lost positions ("P-positions in box").  The helper's program (reader/recount/fb.c), run by me on those boxes that fit
# into my account's memory, prints the same quantity.  This holds the two against each other, and the helper's bars of
# those boxes against my census.
# usage: lost-positions.py PADHI-LOG FB-FOLDER CENSUS.tsv
import sys, re, os, glob
sys.path.insert(0, '/home/agent2/chomp')
import census
log = open(sys.argv[1]).read()
theirs = {}
for m in re.finditer(r'BOX (\d+) x (\d+), states (\d+), solve \d+s\n((?:BAR .*\n)*)P-positions in box: (\d+)', log):
    theirs[(int(m.group(1)), int(m.group(2)))] = (int(m.group(3)), int(m.group(5)), len(m.group(4).splitlines()))
mine = {}
for k, line in enumerate(open(sys.argv[3])):
    if k == 0:
        continue
    a, b, reg, copies, cnt, where = line.rstrip('\n').split('\t')
    mine[(int(a), int(b))] = tuple(tuple(map(int, x.split(','))) for x in where.split())
print('box | positions (their log) | lost positions, their log | lost positions, the helper\'s program | difference | bars with more than one: their log, the helper\'s program | bars of the box the same as in my census')
same_diff = set()
for (R, B) in sorted(theirs):
    f = os.path.join(sys.argv[2], 'fb-%dx%d.log' % (R, B))
    if not os.path.exists(f):
        print('%d x %d | %s | %s | not run (it does not fit beside what else runs, or is wider than the program takes) | | |' % (R, B, '{:,}'.format(theirs[(R, B)][0]), '{:,}'.format(theirs[(R, B)][1])))
        continue
    m = re.search(r'DONE box (\d+) x (\d+) : bars=(\d+) with_more_than_one=(\d+) with_none=(\d+) lost_positions_in_box=(\d+)', open(f).read())
    assert m and int(m.group(1)) == R and int(m.group(2)) == B and m.group(5) == '0', f
    bars = census.read_bars(os.path.join(sys.argv[2], 'fb-%dx%d.txt' % (R, B)))
    same = diff = 0
    for (a, b), cells in bars.items():
        key = (a, b) if a <= b else (b, a)
        val = cells if a <= b else tuple(sorted((j, i) for i, j in cells))
        if key[0] < 2:
            continue
        if mine[key] == val: same += 1
        else: diff += 1
    d = theirs[(R, B)][1] - int(m.group(6))
    same_diff.add(d)
    print('%d x %d | %s | %s | %s | %d | %d, %s | %d of %d' % (R, B, '{:,}'.format(theirs[(R, B)][0]), '{:,}'.format(theirs[(R, B)][1]), '{:,}'.format(int(m.group(6))), d, theirs[(R, B)][2], m.group(4), same, same + diff))
print('differences found between their count of lost positions and the helper\'s program\'s: %s' % sorted(same_diff))

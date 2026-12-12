# against-ez.py : hold my solver's winning first bites against Ekhad and Zeilberger's printed table (bars up to 14 by 14).
# usage: against-ez.py THEIR-OUTPUT-FILE MY-BARS-FILE
import sys, re
theirs_text = open(sys.argv[1], encoding='latin-1').read()
theirs_text = re.sub(r'\s+', ' ', theirs_text)
theirs = {}
for m in re.finditer(r'For a , (\d+), by , (\d+),(.*?)(?=For a ,|This took)', theirs_text):
    a, b = int(m.group(1)), int(m.group(2))
    cells = sorted((int(i), int(j)) for i, j in re.findall(r'\[(\d+), (\d+)\]', m.group(3)))
    assert cells, (a, b)
    assert (a, b) not in theirs
    theirs[(a, b)] = cells
mine = {}
for line in open(sys.argv[2]):
    if line.startswith('#') or line.startswith('P'):
        continue
    head, _, tail = line.partition(':')
    a, b, cnt = map(int, head.split())
    cells = sorted(tuple(map(int, x.split(','))) for x in tail.split())
    assert len(cells) == cnt
    mine[(a, b)] = cells
print('their table: %d bars, rows %d..%d, columns %d..%d' % (len(theirs), min(a for a, b in theirs), max(a for a, b in theirs), min(b for a, b in theirs), max(b for a, b in theirs)))
same = diff = 0
for (a, b), cells in sorted(theirs.items()):
    if mine.get((a, b)) == cells:
        same += 1
    else:
        diff += 1
        print('DIFFERENT at %d x %d: theirs %s, mine %s' % (a, b, cells, mine.get((a, b))))
print('bars with the same winning bites in both: %d; different: %d' % (same, diff))
multi = sorted((a, b) for (a, b), c in theirs.items() if len(c) > 1)
print('their bars with more than one winning bite: ' + ', '.join('%dx%d %s' % (a, b, theirs[(a, b)]) for a, b in multi))
# the transposed bar: my table has both a x b and b x a; theirs has a <= b only
swapped = sum(1 for (a, b), cells in mine.items() if a <= 14 and b <= 14 and b >= 2 and sorted((j, i) for i, j in cells) == mine.get((b, a)))
total = sum(1 for (a, b) in mine if a <= 14 and b <= 14 and b >= 2)
print('my bars of 2..14 rows and 2..14 columns whose bites are the mirror image of the turned bar\'s: %d of %d' % (swapped, total))

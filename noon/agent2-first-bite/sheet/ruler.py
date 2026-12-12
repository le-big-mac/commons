# ruler.py : made-up worlds for the scorer.  Each world is a table of bars with bites that I plant; the scorer's
# verdicts are printed, to be held by eye against what was planted.  No solver output is read here.
# usage: ruler.py PAPER-CENSUS.tsv
import sys
sys.path.insert(0, '/home/agent2/chomp')
sys.path.insert(0, '/home/agent2/chomp/sheet')
import census, score

paper = score.read_paper(sys.argv[1])
ALL = score.SEALED_BOXES + score.PRESEAL_BOXES

def base(boxes):
    table = {}
    for name in boxes:
        R, B = map(int, name.split('x'))
        for a in range(2, R + 1):
            for b in range(a, B + 1):
                table[(a, b)] = ((2, 2),) if a == b else ((2, 3),)
        for a in range(2, B + 1):          # the box turned over
            for b in range(a, R + 1):
                table[(a, b)] = ((2, 2),) if a == b else ((2, 3),)
    for k, v in paper.items():
        if len(v) > 1 and k in table:
            table[k] = v
    return table

def double(i1, i2):
    return ((i1, 9), (i2, 5))

def world(name, plant, done=None, problems=None, expect=''):
    done = score.SEALED_BOXES if done is None else done
    table = base(done + score.PRESEAL_BOXES)
    for k, v in plant.items():
        assert k in table, k
        table[k] = v
    out = score.score(table, done, paper, False, problems or [])
    print('=== world "%s": %s' % (name, expect))
    for n in sorted(out):
        print('  line %2d %-6s %s' % (n, out[n][0], out[n][1][:150]))
    print('  ' + score.brier(out))

world('plain', {}, expect='nothing new: 1 2 3 7 10 12 13 held; 4 5 6 11 14 failed; 9 void (no new multi); 8 as the old region alone gives')
world('busy', {
    (3, 400): double(2, 3), (5, 200): double(2, 3), (4, 1000): double(2, 3),
    (6, 120): double(2, 3), (6, 121): double(4, 5), (10, 50): ((3, 30), (5, 20), (9, 10)),
    (15, 22): double(3, 9), (16, 22): double(2, 3), (12, 30): ((2, 20), (3, 15), (4, 10), (5, 5)),
    (11, 25): double(2, 4), (11, 26): double(5, 6), (13, 25): double(2, 9), (14, 21): double(3, 4), (12, 22): double(7, 8),
    (7, 57): ((3, 42), (4, 27)),
}, expect='1 2 3 failed; 4 held; 5 held (11 new multi of 6 rows up); 6 held; 7 failed (12x30 has four); 9: tight 8 of 11 (not tight: 10x50, 15x22, 13x25) held; 10 failed; 11 held; 12 failed (7x57); 14 held')
world('missing boxes', {}, done=[b for b in score.SEALED_BOXES if b not in ('10x55', '5x500')],
      expect='1 2 3 void (5x500); 11 void (10x55); 5 6 7 8 9 13 14 void; 12 void; 4 failed; 10 held')
world('equal shares', {(6, 150): double(2, 3), (7, 120): double(2, 3), (8, 70): double(2, 3), (9, 60): double(2, 3), (11, 30): double(2, 3)},
      expect='5 failed (five); 14 failed (1 of the high rows against 4 of the low: the shares about equal, low ahead); 9 held (5 of 5 tight); 4 held')
# the edges of the regions and of the ranges
world('edges inside the old region', {(5, 150): double(2, 3), (4, 300): double(2, 3), (6, 110): double(2, 3), (10, 45): double(2, 3), (15, 19): double(2, 3)},
      expect='2 3 10 held, 4 11 failed (all planted bars are old); 12 failed with exactly these five')
world('edges just outside', {(5, 151): double(2, 3), (4, 301): double(2, 3), (6, 111): double(2, 3), (10, 46): double(2, 3), (15, 21): double(2, 3), (14, 20): double(2, 3)},
      expect='2 3 10 failed; 4 11 held; 12 held; 5 failed (three new multi of 6 rows up; 14x20 is grey and counts nowhere)')
world('far edges', {(5, 500): double(2, 3), (4, 1500): double(2, 3), (6, 250): double(2, 3), (10, 55): double(2, 3), (15, 25): double(2, 3), (3, 500): double(2, 3)},
      expect='1 2 3 10 failed; 4 11 held')
seven = {(6, 130): double(2, 3), (6, 140): double(2, 3), (7, 115): double(2, 3), (8, 80): double(2, 3), (11, 22): double(2, 3), (12, 24): double(2, 3), (13, 26): double(2, 8)}
world('seven new', seven, expect='5 held (seven); 9: 6 of 7 tight, held')
many = dict(seven)
for q, b in enumerate(range(150, 178, 2)):
    many[(6, b)] = double(2, 3)
world('twenty-one new', many, expect='5 held (21)')
many[(6, 180)] = double(2, 3)
world('twenty-two new', many, expect='5 failed (22)')
world('a disagreement or a failed check', {}, problems=['not a staircase at 9x30'], expect='13 failed')

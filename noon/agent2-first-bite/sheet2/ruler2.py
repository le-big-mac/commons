# ruler2.py : made-up worlds for the second sheet's scorer; no solver output is read here.
import sys
sys.path.insert(0, '/home/agent2/chomp/sheet2')
import score2

def world(name, plant, have=None, expect=''):
    have = list(score2.SETS) if have is None else have
    table = {}
    for n in score2.SETS:
        for k in score2.SETS[n]:
            table[k] = ((2, 3),)
    for k in plant:
        assert k in table, k
        table[k] = ((2, 9), (3, 5))
    out = score2.score(table, have)
    print('=== world "%s": %s' % (name, expect))
    for n in sorted(out):
        print('  line %d %-6s %s' % (n, out[n][0], out[n][1]))
    print('  ' + score2.brier(out))

world('none anywhere', [], expect='1 2 held; 3 failed; 4 failed (0 against 0); 5 failed (none)')
world('short bars only', [(14, 22), (15, 21), (16, 23), (12, 31)], expect='1 2 3 held; 4 held (4 of 22 against 0 of 35); 5 held (four)')
world('long bars only', [(8, 66), (8, 90), (10, 46), (10, 55)], expect='1 2 failed; 3 failed; 4 failed; 5 held (four)')
world('equal shares', [(8, 70), (8, 71), (8, 72), (10, 50), (10, 51), (10, 52), (10, 53), (14, 21), (14, 28), (15, 25), (12, 36)],
      expect='4: short 4 of 22, long 7 of 35: 4*35 = 140 against 7*22 = 154: failed; 3 held (three); 5 failed (eleven)')
world('one short more than equal', [(8, 70), (8, 71), (8, 72), (10, 50), (10, 51), (10, 52), (10, 53), (14, 21), (14, 28), (15, 25), (12, 36), (16, 21)],
      expect='4: short 5 of 22, long 7 of 35: 175 against 154: held')
world('edges of the sets', [(8, 65 + 1), (10, 55), (12, 31), (14, 28), (15, 21), (16, 23)], expect='1 2 failed; 3 held (three); 5 held (six)')
world('seven', [(8, 66), (10, 55), (12, 31), (14, 28), (15, 21), (16, 23), (16, 22)], expect='5 failed (seven)')
world('one', [(14, 25)], expect='3 failed (one); 5 failed (one); 4 held (1 of 22 against 0)')
world('a box missing', [(14, 25), (15, 22)], have=['S8', 'S12', 'S14', 'S15', 'S16'], expect='2 void; 4 5 void; 1 held; 3 held')

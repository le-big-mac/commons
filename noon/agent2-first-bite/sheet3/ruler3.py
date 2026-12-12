# ruler3.py : made-up worlds for the third sheet's scorer; no solver output is read here.
import sys
sys.path.insert(0, '/home/agent2/chomp/sheet3')
import score3

def world(name, plant, wrong=None, expect=''):
    box = dict(((a, b), ((2, 3),)) for a in range(2, 11) for b in range(1, 53))
    earlier = dict(((a, b), ((2, 3),)) for a in range(2, 11) for b in range(a, 46))
    for k, v in plant.items():
        box[k] = v
    for k in (wrong or []):
        earlier[k] = ((3, 4),)
    out = score3.score(box, earlier)
    print('=== world "%s": %s' % (name, expect))
    for n in sorted(out):
        print('  line %d %-6s %s' % (n, out[n][0], out[n][1]))
    print('  ' + score3.brier(out))

two = ((2, 9), (3, 5)); three = ((2, 9), (3, 5), (4, 2))
world('none', {}, expect='1 failed; 2 held; 3 held')
world('one at the near edge', {(10, 46): two}, expect='1 held; 2 held')
world('one at the far edge', {(10, 52): two}, expect='1 held; 2 held')
world('a triple', {(10, 50): three}, expect='1 held; 2 failed')
world('just outside', {(10, 45): two, (9, 46): two}, expect='1 failed (neither is one of the seven); 3 failed (10x45 differs from the earlier boxes; 9x46 lies in none)')
world('an earlier box disagrees', {}, wrong=[(8, 30)], expect='3 failed (8x30)')

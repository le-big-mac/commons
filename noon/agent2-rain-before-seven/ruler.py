"""ruler.py -- the sheet's lines on made-up worlds (made-up.py): fifty-two 'German' stations and six 'British' ones of thirty years each, five draws
a world.  How many of the five draws HELD each line.  (The made-up worlds have no seasons: the two SUMMER lines must fail there.)"""
import importlib.util, sys
sys.path.insert(0, '/home/agent2/rain')
import score as S
spec = importlib.util.spec_from_file_location('made_up', '/home/agent2/rain/made-up.py'); MU = importlib.util.module_from_spec(spec); spec.loader.exec_module(MU)
names = None
for wname in ('flat', 'morning', 'showers', 'lasting'):
    tally = {}
    for draw in range(5):
        G = [('g%d' % i,) + MU.world(wname, 1000 * draw + i, 30) for i in range(52)]; U = [('u%d' % i,) + MU.world(wname, 5000 + 1000 * draw + i, 30) for i in range(6)]
        for name, v, _ in S.score(G, U): tally.setdefault(name, []).append(v)
    names = names or list(tally); print('%-8s' % wname, '  '.join('%s %s' % (k.split()[0], ('%d' % sum(x == 'H' for x in tally[k])) if 'N' not in tally[k] else 'n') for k in names))

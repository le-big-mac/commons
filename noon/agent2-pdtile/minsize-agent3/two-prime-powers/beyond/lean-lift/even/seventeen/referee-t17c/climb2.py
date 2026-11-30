"""Referee's second search: climbs (target.climb) started from the best laying of the brief's multiset for each
3-split (read from run-lay.out), lifted to Z_(9*85085) so that the second 3-adic digit can move (III), then from
built starts.  usage: climb2.py SEED SECONDS [splits a,b,c ...]"""
import sys, re, time, random, ast
from target import climb, build
from rowtest import cols, SPLITS, STAT, report, gen_built
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rnd = random.Random(seed); t0 = time.time()
lay = {}
for line in open('run-lay.out', encoding='utf-8'):
    m = re.match(r"lay, (?:all layings of|seeds and exchanges for) \(([0-9, ]+)\) ?:.*classes[^:]*: (\[\[.*\]\])\s*$", line)
    if m:
        s = tuple(int(x) for x in m.group(1).split(',')); lay[s] = ast.literal_eval(m.group(2))
todo = [s for s in SPLITS if len(s) > 1 and s not in ((15, 1, 1), (16, 1), (14, 2, 1))]
if len(sys.argv) > 3: todo = [tuple(int(x) for x in a.split(',')) for a in sys.argv[3:]]
per = secs / len(todo)
for split in todo:
    t1 = time.time(); out = []
    if split in lay:
        B, n = build(lay[split], n3=9, dig2={e: 0 for e in range(17)})
        out.append(('from the best laying', ) + climb(split, rnd, t1 + per * 0.6, start=(B, n)))
    out.append(('from a built start', ) + climb(split, rnd, t1 + per))
    print('climb', split, out, ' largest total met for this split', STAT[split]['total'], '/ row', sum(cols(split)[:3]), ' II met', STAT[split]['II'], ' III met', STAT[split]['III'], flush=True)
report('climb2', seed, t0)

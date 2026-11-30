"""Referee's third search: strict climbs (a move is kept only if the exact count does not fall) from the best
multisets known for each 3-split: the best laying of the brief's multiset (run-lay.out, lifted to Z_(9*85085)) and the
best multiset of the built run (run-built-101.out).  Every multiset counted goes through rowtest.check.
usage: climb3.py SEED SECONDS splits..."""
import sys, re, time, random, ast
from target import build, move, to_B, from_B
from rowtest import check, cols, STAT, report
from refcount import split3
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rnd = random.Random(seed); t0 = time.time()
todo = [tuple(int(x) for x in a.split(',')) for a in sys.argv[3:]]
starts = {s: [] for s in todo}
for line in open('run-lay.out', encoding='utf-8'):
    m = re.match(r"lay, (?:all layings of|seeds and exchanges for) \(([0-9, ]+)\) ?:.*classes[^:]*: (\[\[.*\]\])\s*$", line)
    if m:
        s = tuple(int(x) for x in m.group(1).split(',') if x.strip())
        if s in starts: starts[s].append(('the best laying',) + build(ast.literal_eval(m.group(2)), n3=9, dig2={e: 0 for e in range(17)}))
for line in open('run-built-101.out', encoding='utf-8'):
    m = re.match(r"\s+\(([0-9, ]+)\) \d+\s+total.* best: \((\[[0-9, ]+\]), (\d+), '(\w+)'\)\s*$", line)
    if m:
        s = tuple(int(x) for x in m.group(1).split(',') if x.strip())
        if s in starts: starts[s].append(('the best of the built run', ast.literal_eval(m.group(2)), int(m.group(3))))
per = secs / max(1, sum(len(v) for v in starts.values()))
for split in todo:
    for name, B, n in starts[split]:
        state = from_B(B, n); first = cur = check(B, n, 'climb3 start', derived=False)['total']; steps = 0; t_end = time.time() + per
        while time.time() < t_end:
            st2 = move(state, rnd); B2, n2 = to_B(st2)
            if split3(B2, n2)[0] != split: continue
            v = check(B2, n2, 'climb3', derived=False)['total']; steps += 1
            if v >= cur: state, cur = st2, v
        print('strict climb', split, 'from', name, ': start', first, ' steps', steps, ' end', cur, to_B(state) if cur > first else '', ' row', sum(cols(split)[:3]), flush=True)
report('climb3', seed, t0)

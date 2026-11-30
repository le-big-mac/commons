"""Referee's aimed family for III in the rows with three odd classes: the best laying of the brief's multiset for
the 3-split (run-lay.out), on Z_(9*85085); at level 2 of 3 every class of c elements gets the sub-split (c-2,1,1)
((1,1,1) for a class of three), the two single elements chosen in every way or at random.  Every multiset goes
through rowtest.check.  usage: sub2.py SECONDS"""
import sys, re, ast, time, random, itertools
from target import build
from rowtest import check, cols, STAT, report
secs = float(sys.argv[1]); rnd = random.Random(9); t0 = time.time()
lay = {}
for line in open('run-lay.out', encoding='utf-8'):
    m = re.match(r"lay, (?:all layings of|seeds and exchanges for) \(([0-9, ]+)\) ?:.*classes[^:]*: (\[\[.*\]\])\s*$", line)
    if m: lay[tuple(int(x) for x in m.group(1).split(',') if x.strip())] = ast.literal_eval(m.group(2))
todo = [(11, 3, 3), (9, 5, 3), (7, 7, 3), (7, 5, 5)]
per = secs / len(todo)
for split in todo:
    cl = lay[split]; t1 = time.time(); best = (0, None); k = 0
    pairs = [list(itertools.combinations(L, 2)) if len(L) > 3 else [None] for L in cl]
    allc = list(itertools.product(*pairs)); rnd.shuffle(allc)
    for choice in allc:
        if time.time() - t1 > per: break
        dig = {}
        for L, pr in zip(cl, choice):
            if pr is None:
                for i, e in enumerate(L): dig[e] = i            # (1,1,1)
            else:
                for e in L: dig[e] = 0
                dig[pr[0]] = 1; dig[pr[1]] = 2
        B, n = build(cl, n3=9, dig2=dig); res = check(B, n, 'sub2', derived=(k % 20 == 0)); k += 1
        if res['total'] > best[0]: best = (res['total'], B, n, res['N'], res['II'], res['III'])
    print('sub-splits at level 2 for', split, ':', k, 'of', len(allc), 'choices; largest total', best[0], '/ row', sum(cols(split)[:3]), ' N, II, III:', best[3:], ' multiset:', best[1], 'on Z_%d' % best[2], flush=True)
report('sub2', 9, t0)

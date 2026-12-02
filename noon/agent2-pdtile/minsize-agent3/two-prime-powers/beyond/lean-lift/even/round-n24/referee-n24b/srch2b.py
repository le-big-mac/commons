# Referee n24b: the two heavy lists (14,4,2,2,2), (16,2,2,2,2) with (10,4,2^5) or (12,2^6) at 7 and a full group
# with single elements at 11 laid into the largest class of 7 (the cases that my argument does not close).
# usage: srch2b.py SECONDS SEED
import random, sys, time
import cntb, buildb, srchb
seconds, seed = float(sys.argv[1]), int(sys.argv[2])
rng = random.Random(seed)
combos = [(lst, l7) for lst in ((14,4,2,2,2), (16,2,2,2,2)) for l7 in ((10,4,2,2,2,2,2), (12,2,2,2,2,2,2))]
per = seconds / len(combos)
MET = {(14,4,2,2,2): 27616, (16,2,2,2,2): 26984}
for lst, l7 in combos:
    t_end = time.time() + per
    overall = (-1, None, None); runs = 0; total = 0
    while time.time() < t_end - 3:
        first = []
        for k, s in enumerate(lst):
            first += [k] * s
        r25 = buildb.second_digits(first, {0: buildb.SPLIT[lst[0]]}, rng)
        # 7: the largest class of 7 (residue 0) takes elements at random; the rest by the list
        r7 = []
        for c, s in enumerate(l7):
            r7 += [c] * s
        rng.shuffle(r7)
        big7 = [j for j in range(24) if r7[j] == 0]
        # 11: one full group with single elements, the single elements inside the largest class of 7
        form = rng.choice([(14,) + (1,) * 10, (9, 6) + (1,) * 9, (12, 3) + (1,) * 9, (4,) + (2,) * 10])
        r11 = [None] * 24
        if form[0] == 4:
            r11 = buildb.classes(form, 11, rng)
        else:
            nsing = sum(1 for x in form if x == 1)
            sing = rng.sample(big7, min(nsing, len(big7)))
            others = [j for j in range(24) if j not in sing]
            rng.shuffle(others)
            while len(sing) < nsing:
                sing.append(others.pop())
            res = 0
            for j in sing:
                r11[j] = res; res += 1
            q = 0
            for s in form:
                if s > 1:
                    for j in others[q:q + s]:
                        r11[j] = res
                    q += s; res += 1
        b, B, br, c = srchb.anneal([r25, r7, r11], [1, 2], min(per / 3, t_end - time.time()), rng, True, t0=200.0, t1=5.0)
        runs += 1; total += c
        if b > overall[0]:
            overall = (b, B, br)
    b, B, br = overall
    r = buildb.parts(B, 1925, 1)
    print('END heavy', buildb.fmt(lst), 'start with', buildb.fmt(l7), 'at 7 and single elements of 11 in its largest class; seed', seed, 'runs', runs, 'exact counts', total,
          'largest Nprime', b, '(the text met', MET[lst], ') parts', {x: r[x] for x in ('p', 'hi', 'a', 't2', 't2_not_a')}, 'sizes at 7', srchb.sizes(br[1]), 'at 11', srchb.sizes(br[2]))

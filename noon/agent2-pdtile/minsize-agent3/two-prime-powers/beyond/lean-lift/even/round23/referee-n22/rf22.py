# Referee: a family aimed at Lemma F22 (two live levels of 7 with signings at the upper one), modulus 245 * (optional cofactor).
# Every multiset goes through rcheck.check (all clauses asserted, F22's four among them).
# usage: rf22.py MODULUS(245 | it) SEED SECONDS
import sys, time, random
import rcount as rc, rcheck as ck, rgen as rg

n = int(sys.argv[1]); seed = int(sys.argv[2]); secs = float(sys.argv[3])
assert n % 245 == 0 and n % 343 != 0
rnd = random.Random(seed)
LISTS = [(10,2,2,2,2,2,2), (9,3,2,2,2,2,2), (8,4,2,2,2,2,2), (8,3,3,2,2,2,2), (7,5,2,2,2,2,2), (7,4,3,2,2,2,2), (7,3,3,3,2,2,2),
         (6,6,2,2,2,2,2), (6,4,4,2,2,2,2), (4,4,4,4,2,2,2), (11,2,2,2,2,2,1), (7,7,2,2,2,1,1), (12,5,1,1,1,1,1)]
KSPLIT = {10: [(4,1,1,1,1,1,1), (3,2,1,1,1,1,1), (2,2,2,1,1,1,1)], 9: [(3,1,1,1,1,1,1), (2,2,1,1,1,1,1)], 8: [(2,1,1,1,1,1,1)],
          7: [(1,1,1,1,1,1,1)], 11: [(5,1,1,1,1,1,1), (4,2,1,1,1,1,1)], 12: [(6,1,1,1,1,1,1)]}
t0 = time.time(); cnt = 0; withL = 0; bestL = 0; byList = {}
others = {p: k for p, k in rc.factorize(n).items() if p not in (5, 7)}
while time.time() - t0 < secs:
    s = rnd.choice(LISTS if rnd.random() < 0.8 else LISTS[:1] + LISTS[4:5])
    order = list(range(22)); rnd.shuffle(order)
    r7 = [0] * 22; pos = 0; classes = []
    labs = rnd.sample(range(7), 7)
    for sz, lab in zip(s, labs):
        cl = order[pos:pos + sz]; pos += sz; classes.append(cl)
        for t in cl:
            r7[t] = lab
    r49 = list(r7)
    K = classes[0]
    special = None
    for ci, cl in enumerate(classes):
        if ci == 0 and len(cl) in KSPLIT and rnd.random() < 0.9:
            sp = rnd.choice(KSPLIT[len(cl)])
            d2 = rnd.sample(range(7), 7); p2 = 0
            for sz, dig in zip(sp, d2):
                for t in cl[p2:p2 + sz]:
                    r49[t] = r7[t] + 7 * dig
                if sz == sp[0]:
                    special = cl[p2:p2 + sz]
                p2 += sz
        elif rnd.random() < 0.85:
            dig = rnd.randrange(7)
            for t in cl:
                r49[t] = r7[t] + 7 * dig
        else:
            for t in cl:
                r49[t] = r7[t] + 7 * rnd.randrange(7)
    # modulo 5
    mode = rnd.random()
    r5 = [0] * 22
    if mode < 0.45 and special is not None and len(special) <= 4 and len(special) >= 2:
        for j, t in enumerate(special):
            r5[t] = j + 1                       # the big subclass of K and one single element: distinct classes modulo 5
        if len(special) < 4:
            for j, t in enumerate(rnd.sample([t for t in range(22) if t not in special], 4 - len(special))):
                r5[t] = len(special) + j + 1
    elif mode < 0.7:
        five = [cl for cl in classes if len(cl) == 5]
        if five:
            for j, t in enumerate(five[0]):
                r5[t] = j
        else:
            r5 = rg.gen_prime(5, 1, rnd, [order, list(range(22))])
    elif mode < 0.9:
        r5 = rg.gen_prime(5, 1, rnd, [order, list(range(22))])
    res = {49: r49, 5: r5}
    for p, k in others.items():
        res[p ** k] = rg.gen_prime(p, k, rnd, [order, list(range(22))])
    B = ck.crt(res, n)
    r = ck.check(B, n); cnt += 1
    if r['Lprime']:
        withL += 1; bestL = max(bestL, r['Lprime'])
        byList[r['s7']] = byList.get(r['s7'], 0) + 1
print('Lemma F22 family, modulus', n, 'seed', seed, 'seconds', round(time.time() - t0), ':', cnt, 'multisets, every clause of rcheck asserted (F22: at most 128; none of sum 0; none at a d prime to 5; only (10,2^6) or (7,5,2^5)); none failed;', withL, 'multisets had signings at the upper level of 7, the largest number', bestL, '; by structure:', byList)

# Second look: Lemma W7 and Theorem R1644+ where 49 divides the modulus: B one full group at level 1 of 7 with one of the
# seven lists, the laying with the largest W, and second digits of 7 inside the classes (so that divisors with 49 occur).
import sys, random, time
import refcnt as rc, mainlib as ml
seed = int(sys.argv[1]); budget = float(sys.argv[2]); random.seed(seed)
out = open('t_main49-%d.out' % seed, 'w')
TOP = {ml.L7[0]: ((2,2,0,0,0,0,0), (2,2,0,0,0,0,0)), ml.L7[1]: ((4,0,0,0,0,0,0), (2,2,0,0,0,0,0)), ml.L7[2]: ((4,0,0,0,0,0,0), (2,2,0,0,0,0,0)),
       ml.L7[3]: ((4,0,0,0,0,0,0), (4,0,0,0,0,0,0)), ml.L7[4]: ((4,0,0,0,0,0,0), (4,0,0,0,0,0,0)), ml.L7[5]: ((4,0,0,0,0,0,0), (4,0,0,0,0,0,0)), ml.L7[6]: ((4,0,0,0,0,0,0), (4,0,0,0,0,0,0))}
t0 = time.time(); res = []; k = 0
while time.time() - t0 < budget:
    s = ml.L7[k % 7]; y7, z7 = TOP[s]; mode = ['rand', 'cls', 'yz0', 'two'][(k // 7) % 4]; k += 1
    cls7 = random.sample(range(7), 7)
    c7 = [cls7[g] for g in range(7) for _ in range(s[g] - y7[g] - z7[g])]; random.shuffle(c7)
    yv = [cls7[g] for g in range(7) for _ in range(y7[g])]; zv = [cls7[g] for g in range(7) for _ in range(z7[g])]
    r7 = c7 + yv + zv
    if mode == 'rand': d = [random.randrange(7) for _ in range(24)]
    elif mode == 'cls': 
        dd = {c: random.randrange(7) for c in range(7)}; d = [dd[c] for c in r7]            # one second digit for each class
    elif mode == 'yz0': d = [random.randrange(7) for _ in range(16)] + [0] * 8
    else: d = [random.choice((0, 1)) for _ in range(24)]
    r49 = [a + 7 * b for a, b in zip(r7, d)]
    c5 = [1] * 4 + [2] * 4 + [3] * 4 + [4] * 4 + [0] * 8; r3 = [0] * 16 + [1] * 4 + [2] * 4
    el = [rc.crt([r3[q], c5[q], r49[q]], [3, 5, 49]) for q in range(24)]
    r = ml.analyze_main(735, el[:16], el[16:20], el[20:], 'list7=%s mode=%s' % (s, mode), out); res.append(r)
    print(k, s, mode, '| R', r['R'], 'W', r.get('W'), '| A(B)', r['AB'], '| A_7', r['A7'], '| l7', r['l7']); sys.stdout.flush()
print('multisets on Z_735:', len(res), '; seconds', round(time.time() - t0, 1), '; no assertion failed; |R| = W in', sum(1 for r in res if r['R'] == r['W']), '; largest |R| + |A(B)|', max(r['R'] + r['AB'] for r in res))

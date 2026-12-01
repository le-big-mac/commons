import re
s = open('test20.py').read()
s = s.replace("""        if Np > 140:
            V('V20: |N\\'| = %d for %s' % (Np, s))""", """        if Np > 140:
            V('V20: |N\\'| = %d for %s' % (Np, s))
        if Np > 128:
            print('NOTE V-list with |N\\'| = %d above 128' % Np, n, list(A), flush=True)
        if notE:
            stats['v_ki'] = stats.get('v_ki', 0) + 1
            stats['v_ki_maxN'] = max(stats.get('v_ki_maxN', 0), Np)
            stats['v_ki_maxE'] = max(stats.get('v_ki_maxE', 0), E)""")
s = s.replace("""    elif mode == 'deal':""", """    elif mode == 'vbuild':
        while time.time() - t0 < secs:
            n = rnd.choice([35, 35, 385, 455, 245])
            qs = coords(n)
            r5 = rnd.sample(range(5), 5)
            x = rnd.randrange(7)
            if rnd.random() < 0.5:
                blocks = [(r5[0], [0, 1, 2]), (r5[1], [3, 4, 5, 6]), (r5[2], [3, 4, 5, 6]), (r5[3], [3, 4, 5, 6]), (r5[4], [0, 1, 2, x, x])]
            else:
                blocks = [(r5[0], [0, 1, 2]), (r5[1], [0, 1, 2]), (r5[2], [3, 4, 5, 6]), (r5[3], [3, 4, 5, 6]), (r5[4], [3, 4, 5, 6, x, x])]
            A = []
            for c5, l7 in blocks:
                for c7 in l7:
                    res = []
                    for q in qs:
                        if q == 5:
                            res.append(c5)
                        elif q == 7:
                            res.append(c7)
                        elif q == 49:
                            res.append(c7 + 7 * 3)
                        else:
                            res.append(rnd.choice([0, 0, 0, rnd.randrange(q)]))
                    A.append(crt(res, qs))
            k = rnd.choice([0, 0, 1, 1, 2])
            if k:
                A = perturb(A, n, rnd, k)
            check20(A, n, rng, 'vbuild')
    elif mode == 'deal':""")
open('test20.py', 'w').write(s)

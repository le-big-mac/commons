# adds three families to rbcount.py (the analysis part is not touched): dsame, heavy, o7
s = open('rbcount.py').read()
old_main_head = "    if tag.startswith('hand22'):"
assert s.count(old_main_head) == 1
new_block = '''    if tag.startswith('dsame'):
        # rows of three classes of one parity with a signing of three different class sums (differences 10)
        seen = {}
        while time.time() - T0 < tlimit and done < quota:
            n = rnd.choice([15, 15, 45, 105, 75])
            lvl = rnd.randint(1, v3(n))
            cX = [0] * 5
            r0 = rnd.randrange(5)
            typ = rnd.random()
            if mlo % 2 == 1:
                cX[r0] = rnd.choice([-1, 1])
            else:
                if typ < 0.5:
                    r1 = rnd.choice([r for r in range(5) if r != r0])
                    cX[r0] = rnd.choice([-1, 1]); cX[r1] = rnd.choice([-1, 1])
            k, l = rnd.choice([(2, -2), (-2, 2), (2, 4), (-2, -4), (4, 2), (-4, -2)])
            npairs = 1 if (mlo % 2 == 0 and typ >= 0.5) else 0
            B = planted(rnd, n, 5, lvl, cX, k, l, rnd.random() < 0.5, 0, 0)
            if npairs:
                b = rnd.choice(cands(n, lvl, 0, 5, rnd.randrange(5)))
                B += [b, b]
            mm = len(B)
            if not (mlo <= mm <= mhi):
                continue
            j0, cl = split(B, n)
            if j0 is None or len(cl) != 3:
                continue
            analyze(n, B, st, 'dsame n=%d lvl=%d k=%d l=%d' % (n, lvl, k, l))
            done += 1
            bym[mm] = bym.get(mm, 0) + 1
            print('... %d multisets, elapsed %.0f s' % (done, time.time() - T0), flush=True)
    elif tag.startswith('heavy'):
        # heavy structures at the primes other than 3; rows (m) and (m-1,1); moduli prime to 3 as well
        while time.time() - T0 < tlimit and done < quota:
            n = rnd.choice([5, 7, 25, 35, 35, 55, 175, 385, 385, 15, 45, 105, 105])
            mm = rnd.randint(mlo, mhi)
            ps = [p for p in (5, 7, 11) if n % p == 0]
            res = {p: [0] * mm for p in ps}
            for p in ps:
                if rnd.random() < 0.85 and mm >= p:
                    idxs = rnd.sample(range(mm), p - 1)
                    for r, i in enumerate(idxs):
                        res[p][i] = r + 1
                    for _ in range(rnd.choice([0, 0, 1, 2])):
                        res[p][rnd.randrange(mm)] = rnd.randrange(p)
                else:
                    for i in range(mm):
                        res[p][i] = rnd.randrange(p)
            three = [0] * mm
            if n % 3 == 0 and rnd.random() < 0.5:
                three[rnd.randrange(mm)] = 1
            B = []
            for i in range(mm):
                cd = [b for b in range(n) if all(b % p == res[p][i] for p in ps) and (n % 3 != 0 or b % 3 == three[i])]
                B.append(rnd.choice(cd))
            analyze(n, B, st, 'heavy n=%d' % n)
            done += 1
            bym[mm] = bym.get(mm, 0) + 1
    elif tag.startswith('o7'):
        while time.time() - T0 < tlimit and done < quota:
            p = rnd.choice([5, 5, 7])
            n = 9 * p
            A = []
            if rnd.random() < 0.3:
                # three sub-classes with equal sums: bad at 9
                kk = rnd.choice([1, 3, 3])
                for t in (0, 3, 6):
                    cd = [b for b in range(n) if b % 9 == t]
                    A += [rnd.choice(cd) for _ in range(kk)]
            for _ in range(rnd.choice([1, 1, 2, 3])):
                t = rnd.choice([0, 3, 6])
                A += [[b for b in range(n) if b % 9 == t and b % p == r][0] for r in range(p)]
            for _ in range(rnd.choice([0, 0, 1])):
                b = 3 * rnd.randrange(n // 3)
                A += [b, b]
            for _ in range(rnd.choice([0, 0, 1, 2])):
                A.append(3 * rnd.randrange(n // 3))
            if len(A) % 2 == 0:
                A.append(3 * rnd.randrange(n // 3))
            c1 = 1 + 3 * rnd.randrange(n // 3)
            C = [c1, c1]
            if rnd.random() < 0.5:
                c2 = rnd.choice([c1, 1 + 3 * rnd.randrange(n // 3), c1 + 9 if c1 + 9 < n else c1])
                C += [c2, c2]
            B = A + C
            mm = len(B)
            if not (mlo <= mm <= mhi):
                continue
            analyze(n, B, st, 'o7 n=%d' % n)
            done += 1
            bym[mm] = bym.get(mm, 0) + 1
    elif tag.startswith('hand22'):'''
s = s.replace(old_main_head, new_block)
assert s.rstrip().endswith("main()")
open('rbcount.py', 'w').write(s)
print('patched')

228s/.*/        a = rnd.randint(2, a_max) if (mode == 'deep' and a_max >= 2) else rnd.randint(1, a_max)/
232s/.*/            nT = min(19 - q, rnd.choice([0, 0, 1, 1, 2, rnd.randint(0, 19 - q)])) if mode == 'deep' else rnd.randint(0, 19 - q)/
240s/.*/            x = E if (mode == 'top' and rnd.random() < 0.7) else (rnd.choice([0, 0, rnd.randint(0, E)]) if mode == 'deep' else rnd.randint(0, E))/
249s/.*/            s = rnd.choice([R, R, R, 2, 4, 6, 1]) if mode == 'deep' else rnd.choice([1, 2, 2, 2, 3, 4, 4, 6, R, R])/
262s/.*/        if rnd.random() < (0.85 if mode in ('top', 'deep') else 0.7):/
278s/.*/                c = max(cand, key=lambda c: c[1]) if (mode == 'deep' and rnd.random() < 0.7) else rnd.choice(cand)/
147s/.*/                ex[q] = (rnd.choice([2, 2, 3]) if mode == 'deep' else rnd.choice([1, 1, 2, 2, 3])) if r < 0.9 else 0/
149s/.*/                ex[q] = (rnd.choice([2, 2, 3]) if mode == 'deep' else rnd.choice([1, 1, 2, 2, 3])) if r < 0.75 else 0/
151s/.*/                ex[q] = (rnd.choice([2, 2, 3]) if mode == 'deep' else rnd.choice([1, 2, 2, 3])) if r < 0.5 else 0/

import io
p = io.open('t2look.py', encoding='utf-8').read()
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:60]); return s.replace(a, b)
p = rep(p, """                g = rnd.choice(L7[m]); g2 = [g[:7]] + ([g[7:]] if g[7:] else [])
                if len(g2) > 1 and F[7] == 1: g2 = [g]
                if F[7] == 1: rp = lay(7, 1, [g[:7] if len(g) <= 7 else g[:7]], order[:sum(g[:7])] + order[sum(g[:7]):], rnd) if sum(g[:7]) == m else lay(7, 1, [compositions(m, 7, 1, rnd)], order, rnd)
                else: rp = lay(7, F[7], g2, order, rnd)
""", """                g = rnd.choice(L7[m])
                if len(g) <= 7: rp = lay(7, F[7], [g], order, rnd)
                elif F[7] >= 2: rp = lay(7, F[7], [g[:7], g[7:]], order, rnd)
                else: rp = lay(7, 1, [compositions(m, 7, 1, rnd)], order, rnd)
""")
p = rep(p, "            dq = Q + [j for j in dq if j not in Q]\n", "            dq = [j for j in dq if j not in Q] + Q\n")
io.open('t2look.py', 'w', encoding='utf-8').write(p)

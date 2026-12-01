p = 'rtest20.py'
s = open(p, encoding='utf-8').read()
new_fn = '''
def zq(rnd):
    """a signing planned by cosets to be bad at q*5^kq (q = 11, 13, or 121, 169 at the second level of q) in a multiset on a
    modulus with 25 and 7; for kq = 1 level 2 of 5 is made live inside the class of the q-coset"""
    q = rnd.choice([11, 11, 13, 13, 121, 169])
    qp = 11 if q in (11, 121) else 13
    kq = rnd.choice([1, 1, 1, 2])
    idx = list(range(20)); rnd.shuffle(idx)
    r25 = [0] * 20; rq = [0] * 20
    c = rnd.randrange(5)
    co = idx[:qp]; five = idx[qp:qp + 5]; rest = idx[qp + 5:]
    hi = rnd.randrange(q // qp) if q > qp else 0          # the class modulo q/qp when q is a square: all in one class
    def qres(r):
        return r * (q // qp) + hi if q > qp else r          # distinct modulo q, equal modulo q/qp (second level of q)
    perm = list(range(qp)); rnd.shuffle(perm)
    if kq == 1:
        lifts = [0, 1, 2, 3, 4] + [rnd.randrange(5) for _ in range(qp - 5)]; rnd.shuffle(lifts)
        for t, j in enumerate(co):
            r25[j] = c + 5 * lifts[t]; rq[j] = qres(perm[t])
        sq = qres(rnd.randrange(qp))
        l5 = rnd.randrange(5)
        for t, j in enumerate(five):
            r25[j] = t + 5 * (l5 if rnd.random() < 0.6 else rnd.randrange(5)); rq[j] = sq
        for a in range(0, len(rest), 2):
            x5 = rnd.randrange(5); xq = qres(rnd.randrange(qp))
            for j in rest[a:a + 2]:
                r25[j] = x5 + 5 * rnd.randrange(5); rq[j] = xq
    else:
        l0 = rnd.randrange(5)
        for t, j in enumerate(co):
            r25[j] = c + 5 * l0; rq[j] = qres(perm[t])
        sq = qres(rnd.randrange(qp))
        c2 = rnd.randrange(5)
        for t, j in enumerate(five):
            r25[j] = c2 + 5 * t; rq[j] = sq
        for a in range(0, len(rest), 2):
            x = rnd.randrange(25); xq = qres(rnd.randrange(qp))
            for j in rest[a:a + 2]:
                r25[j] = x; rq[j] = xq
    style = rnd.random()
    if style < 0.4:
        r7 = [rnd.randrange(7) for _ in range(20)]
    elif style < 0.7:
        sizes = rnd.choice(LISTS[7]); lab = []
        pm = list(range(7)); rnd.shuffle(pm)
        for sz, t in zip(sizes, pm):
            lab += [t] * sz
        rnd.shuffle(lab); r7 = lab
    else:
        # the q-coset in one class modulo 7 but for a 7-coset inside it
        r7 = [0] * 20
        for t, j in enumerate(co[:7]):
            r7[j] = t
        for j in five + rest:
            r7[j] = rnd.randrange(7)
    A = [crt({25: r25[j], 7: r7[j], q: rq[j]}) for j in range(20)]
    return A, 25 * 7 * q

def climb('''
assert s.count("\ndef climb(") == 1
s = s.replace("\ndef climb(", new_fn, 1)
s = s.replace("""                elif mode == 'blocks':
                    A, n = blocks(rnd); check20(A, n)""", """                elif mode == 'blocks':
                    A, n = blocks(rnd); check20(A, n)
                elif mode == 'zq':
                    A, n = zq(rnd); check20(A, n)""")
s = s.replace("""                    A, n = (plan(rnd) if (mode.endswith('exc') and rnd.random() < 0.7) else blocks(rnd))""",
              """                    A, n = (plan(rnd) if (mode.endswith('exc') and rnd.random() < 0.7) else zq(rnd))""")
assert "elif mode == 'zq':" in s and "else zq(rnd))" in s
open(p, 'w', encoding='utf-8').write(s)
print('edited')

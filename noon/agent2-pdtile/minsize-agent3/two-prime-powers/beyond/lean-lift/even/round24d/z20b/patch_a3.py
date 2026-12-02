"""one-off edit of t_a3.py: the choice of U (random even size; with chance 0.3 the residues modulo 7 of U are k mod 7, so
that fourteen or sixteen elements can be one full group at 7 and the kind E occurs)"""
s = open('t_a3.py').read()
old = s[s.index("    full = [val(t) for t in B]"):s.index("tot = dict(Np=0")]
new = '''    Di = [x for x in range(len(B)) if B[x][0] % 5 == 0]; Ri = [x for x in range(len(B)) if B[x][0] % 5]
    keepD = Di if rng.random() < 0.75 else rng.sample(Di, rng.choice((8, 9, 6, 5, 7)))
    rng.shuffle(Ri)
    sizes = [z for z in (16, 14, 12, 10) if 0 <= z - len(keepD) <= len(Ri)]
    if not sizes: return None
    size = rng.choice(sizes)
    Ui = keepD + Ri[:size - len(keepD)]
    T = [B[x] for x in Ui]
    if style not in ('c', 'c2') and rng.random() < 0.3:
        T = [(t[0], pos % 7, t[2]) for pos, t in enumerate(T)]
    return [val(t) for t in T], n, style

'''
s = s.replace(old, new)
open('t_a3.py', 'w').write(s)

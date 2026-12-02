s = open('t_iii.py').read()
old = """def lift(B): return [L.crt(b % m3, 0, m3, me) for b in B]"""
new = """def lift(B): return [L.crt(b % m3, 0, m3, me) for b in B]
def gen_odd(m, pool):
    t = L.tree(rng, m, K, stay=rng.choice([0.1, 0.3, 0.5]), pairs=False)
    return [L.crt(r, rng.choice(pool), m3, me) for r in t]
def lift5(B, R): return [L.crt(b % m3, r % me, m3, me) for b, r in zip(B, R)]
# built triples with N'(X) of 8 signings (X one full group (4,2,2,2,2) at 5) and split levels of Y, Z below j_X: moduli 243*5*...
LOW = {
 'lowA (X (8,2,2) at 81 with X_8 (4,2,2) at 243, (4,2,2,2,2) at 5; Y (2,2,2) at 3, Z (2,2,2) at 9)': (([0, 0, 0, 0, 81, 81, 162, 162, 27, 27, 54, 54], [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4]), [0, 0, 1, 1, 2, 2], [0, 0, 3, 3, 6, 6]),
 'lowB (the same X; Y (2,2,2) at 3, Z (2,2,2) at 243)': (([0, 0, 0, 0, 81, 81, 162, 162, 27, 27, 54, 54], [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4]), [0, 0, 1, 1, 2, 2], [0, 0, 81, 81, 162, 162]),
 'lowC (X (4,4,4) at 81, (4,2,2,2,2) at 5; Y (2,2,2) at 3, Z (2,2,2) at 9)': (([0, 0, 0, 0, 27, 27, 27, 27, 54, 54, 54, 54], [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4]), [0, 0, 1, 1, 2, 2], [0, 0, 3, 3, 6, 6]),
}"""
assert s.count(old) == 1; s = s.replace(old, new)
old = """elif mode == 'tree':"""
new = """    if me % 5 == 0 and K >= 5:
        for name, ((X, R), Y, Z) in LOW.items():
            one(lift5(X, R), lift(Y), lift(Z), name); N += 1
elif mode == 'treeodd':
    for it in range(cnt):
        pool = [rng.randrange(me) for _ in range(rng.choice([1, 2, 3, 5]))] if me > 1 else [0]
        one(gen_odd(12, pool), gen(6, pool), gen(6, pool)); N += 1
elif mode == 'climblow':
    (X, R), Y, Z = LOW[sorted(LOW)[seed % 3]]
    X, Y, Z = lift5(X, R), lift(Y), lift(Z)
    cur = one(X, Y, Z); N += 1
    for it in range(cnt):
        T = [list(X), list(Y), list(Z)]; w = rng.choice([0, 0, 1, 2]); i = rng.randrange(len(T[w]))
        r = rng.random()
        if r < 0.3: T[w][i] = rng.randrange(n)
        elif r < 0.8: T[w][i] = (T[w][i] + rng.choice([1, 2, 3, 4]) * (n // rng.choice([3, 9, 27, 81, 243, 5]))) % n
        else: T[w][i] = T[w][rng.randrange(len(T[w]))]
        t = one(*T); N += 1
        if t >= cur - 1500: X, Y, Z = T; cur = t
elif mode == 'tree':"""
assert s.count(old) == 1; s = s.replace(old, new)
open('t_iii.py', 'w').write(s)

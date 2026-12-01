s = open("chk20.py").read()
old = "def gen_blocks(rnd):\n"
new = '''def gen_two5p(rnd):
    """planned: a signing bad at 5^L*q and not at 5^L or q ("column minus row": q-1 elements + in one class of 5 at
    level L, on the q-1 residues other than z0; four elements - in the four other classes, on z0), the other elements
    in cancelling pairs; two live levels of 5 where the plan allows; the other primes structured or random"""
    n = rnd.choice([1925, 2275, 25025, 25025, 175, 275, 325, 1925, 2275])
    Q = [q for q in (7, 11, 13) if n % q == 0]
    q = rnd.choice(Q); L = rnd.choice([1, 1, 2])
    d1 = [0] * 20; d2 = [0] * 20; rq = {p: [0] * 20 for p in Q}
    x0 = rnd.randrange(5); z0 = rnd.randrange(q); xs = [x for x in range(5) if x != x0]; zs = [z for z in range(q) if z != z0]
    col = list(range(q - 1)); row = list(range(q - 1, q + 3)); rest = list(range(q + 3, 20))
    if L == 1:
        for j, i in enumerate(col): d1[i] = x0; rq[q][i] = zs[j]; d2[i] = j % 5 if rnd.random() < 0.9 else rnd.randrange(5)
        for j, i in enumerate(row): d1[i] = xs[j]; rq[q][i] = z0; d2[i] = rnd.randrange(5)
        for u in range(0, len(rest) - 1, 2):
            a, b = rest[u], rest[u + 1]
            d1[a] = d1[b] = rnd.randrange(5); rq[q][a] = rq[q][b] = rnd.randrange(q)
            d2[a] = rnd.randrange(5); d2[b] = d2[a] if rnd.random() < 0.6 else rnd.randrange(5)
    else:
        c = rnd.randrange(5); oth = [x for x in range(5) if x != c]
        for j, i in enumerate(col): d1[i] = c; d2[i] = x0; rq[q][i] = zs[j]
        for j, i in enumerate(row): d1[i] = c; d2[i] = xs[j]; rq[q][i] = z0
        for u in range(0, len(rest) - 1, 2):
            a, b = rest[u], rest[u + 1]
            d1[a] = d1[b] = oth[(u // 2) % 4] if rnd.random() < 0.85 else rnd.randrange(5)
            d2[a] = d2[b] = rnd.randrange(5); rq[q][a] = rq[q][b] = rnd.randrange(q)
    blocks = [col, row, rest] if rnd.random() < 0.5 else [col + row, rest]
    for p in Q:
        if p != q:
            rq[p] = resq(rnd, p, blocks)
            if rnd.random() < 0.3: rq[p] = [rq[p][0]] * 20
    for _ in range(rnd.choice([0, 0, 0, 1, 2])):
        i = rnd.randrange(20); t = rnd.randrange(3)
        if t == 0: d1[i] = rnd.randrange(5)
        elif t == 1: d2[i] = rnd.randrange(5)
        else: rq[q][i] = rnd.randrange(q)
    mods = [25] + Q; res = [[a + 5 * b for a, b in zip(d1, d2)]] + [rq[p] for p in Q]
    A = [crt([res[t][i] for t in range(len(mods))], mods) for i in range(20)]
    return n, A

def gen_blocks(rnd):
'''
assert old in s; s = s.replace(old, new, 1)
old = '"two5": gen_two5, '
new = '"two5": gen_two5, "two5p": gen_two5p, '
assert old in s; s = s.replace(old, new)
open("chk20.py", "w").write(s)

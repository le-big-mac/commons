# at4-cover.py ZIP H NAME... : the exact cover search (Knuth's Algorithm X on dictionaries; every cell of the pile in exactly one cross) on
# named graphs of the census export, as a second exact method beside the mixed-integer program of at4-search.py.  Prints the answer and
# the number of choices tried; it has no budget of its own (the caller's timeout is its limit).
import sys, zipfile, time
sys.setrecursionlimit(100000)
def sparse6(s):
    s = s.strip(); b = [ord(c) - 63 for c in s[1:]]
    if b[0] <= 62: n = b[0]; data = b[1:]
    else: n = (b[1] << 12) | (b[2] << 6) | b[3]; data = b[4:]
    k = max(1, (n - 1).bit_length()); bits = [(x >> i) & 1 for x in data for i in (5, 4, 3, 2, 1, 0)]; v = 0; nbr = [[] for _ in range(n)]; i = 0
    while i + 1 + k <= len(bits):
        bb = bits[i]; x = 0
        for t in bits[i + 1:i + 1 + k]: x = (x << 1) | t
        i += 1 + k
        if bb: v += 1
        if v >= n: break
        if x > v: v = x
        else: nbr[x].append(v); nbr[v].append(x)
    return nbr
def cover(nbr, h):
    n = len(nbr); cells = [(v, z) for v in range(n) for z in range(1, h + 1)]
    Y = {c: [c] + [(u, c[1]) for u in nbr[c[0]]] + [(c[0], z) for z in (c[1] - 1, c[1] + 1) if 1 <= z <= h] for c in cells}
    X = {c: set() for c in cells}
    for o, items in Y.items():
        for it in items: X[it].add(o)
    tried = [0]
    def select(r):
        cols = []
        for j in Y[r]:
            for i in X[j]:
                for k in Y[i]:
                    if k != j: X[k].remove(i)
            cols.append(X.pop(j))
        return cols
    def deselect(r, cols):
        for j in reversed(Y[r]):
            X[j] = cols.pop()
            for i in X[j]:
                for k in Y[i]:
                    if k != j: X[k].add(i)
    def solve():
        if not X: return True
        c = min(X, key=lambda c: len(X[c]))
        for r in sorted(X[c]):
            tried[0] += 1; cols = select(r)
            if solve(): return True
            deselect(r, cols)
        return False
    return solve(), tried[0]
z = zipfile.ZipFile(sys.argv[1]); H = int(sys.argv[2])
for name in sys.argv[3:]:
    nbr = sparse6(z.read(name).decode('ascii')); t0 = time.time(); ans, tried = cover(nbr, H)
    print('%s on %d points, %d layers: %s by the exact cover search; choices tried: %d (%.0f s)' % (name, len(nbr), H, 'A PERFECT PACKING' if ans else 'none', tried, time.time() - t0), flush=True)

# Lemma C14 on Z_125, exhaustive over the trees of fourteen elements of depth 3 (the same list, in the same order,
# as in t_c14.py): the trees with index from..to.   usage: t_z125.py from to out
import sys, time, json, itertools
from functools import lru_cache
import rb
a0 = int(sys.argv[1]); a1 = int(sys.argv[2]); out = sys.argv[3]
def parts(n, k, mxp=None):
    if mxp is None: mxp = n
    if n == 0: yield (); return
    if k == 0: return
    for f in range(min(n, mxp), 0, -1):
        for r in parts(n - f, k - 1, f):
            yield (f,) + r
@lru_cache(None)
def shapes(n, p, depth):
    if depth == 0: return (n,)
    outl = []
    for part in parts(n, p):
        groups = [(s, len(list(g))) for s, g in itertools.groupby(part)]
        ch = [list(itertools.combinations_with_replacement(range(len(shapes(s, p, depth - 1))), c)) for s, c in groups]
        for combo in itertools.product(*ch):
            kids = []
            for (s, c), sel in zip(groups, combo):
                sub = shapes(s, p, depth - 1)
                kids += [sub[i] for i in sel]
            outl.append(tuple(kids))
    return tuple(outl)
def residues(shape, p, level):
    if isinstance(shape, int): return [0] * shape
    r = []
    for j, kid in enumerate(shape):
        r += [j * p ** level + x for x in residues(kid, p, level + 1)]
    return r
t0 = time.time()
sh = shapes(14, 5, 3)
st = {}; nf = 0; fails = []; done = 0
for k in range(a0, min(a1, len(sh))):
    D = residues(sh[k], 5, 0)
    try:
        rb.analyse14(D, 125, st)
    except rb.Fail as e:
        nf += 1; fails.append(str(e))
    done += 1
    if time.time() - t0 > 690: break
res = dict(trees=len(sh), first=a0, last=a0 + done - 1, done=done, failures=nf, examples=fails[:10], stats=dict(sorted(st.items())), seconds=round(time.time() - t0, 1))
json.dump(res, open(out, "w"), indent=1)
print(json.dumps(res))

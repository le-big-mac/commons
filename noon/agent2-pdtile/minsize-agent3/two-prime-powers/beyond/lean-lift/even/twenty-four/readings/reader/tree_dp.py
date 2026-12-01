# Reader's own maximisation of the "sum over the tree" for the powers of 3.
# State: the multiset of class sizes (elements, any parity).  At a level one class parts into (a,b,c), a>=b>=c>=0, b>=1;
# gain  E(a,b,c) * prod over the other classes of C0(size);  value = max total gain over all orders.  No limit on the levels.
import sys, math
from functools import lru_cache
sys.setrecursionlimit(100000)

def C0(s):
    return math.comb(s, s // 2) if s % 2 == 0 else 0

def E0(a, b, c):
    tot = 0
    for s in range(-min(a, b, c), min(a, b, c) + 1):
        if (a + s) % 2 or (b + s) % 2 or (c + s) % 2:
            continue
        tot += math.comb(a, (a + s) // 2) * math.comb(b, (b + s) // 2) * math.comb(c, (c + s) // 2)
    return tot

def Z(a, b, c):
    return C0(a) * C0(b) * C0(c)

def E(a, b, c):
    return E0(a, b, c) - Z(a, b, c)

def splits(x):
    for c in range(0, x // 3 + 1):
        for b in range(max(c, 1), (x - c) // 2 + 1):
            a = x - b - c
            if a >= b:
                yield (a, b, c)

@lru_cache(maxsize=None)
def best(state):
    # returns (value, tuple of (parting class, split, gain))
    bv, bt = 0, ()
    seen = set()
    for i, x in enumerate(state):
        if x in seen or x < 2:
            continue
        seen.add(x)
        rest = state[:i] + state[i + 1:]
        prod = 1
        for s in rest:
            prod *= C0(s)
        for (a, b, c) in splits(x):
            gain = E(a, b, c) * prod
            new = tuple(sorted(rest + tuple(t for t in (a, b, c) if t), reverse=True))
            v, t = best(new)
            if gain + v > bv:
                bv, bt = gain + v, ((x, (a, b, c), gain),) + t
    return bv, bt

def best_with_first(m, sp):
    a, b, c = sp
    gain = E(a, b, c)
    v, t = best(tuple(sorted((t for t in sp if t), reverse=True)))
    return gain + v, ((m, sp, gain),) + t

if __name__ == "__main__":
    even_only = "--all-parities" not in sys.argv
    for m in [int(x) for x in sys.argv[1:] if x.isdigit()]:
        if even_only:
            # all classes even: work in elements but only even splits (the odd ones are run with --all-parities)
            pass
        v, t = best((m,))
        t = [x for x in t if x[2] > 0]
        print(f"TREE m={m} best={v} parts={'+'.join(str(x[2]) for x in t)} tree={' ; '.join(f'{x[0]}->{x[1]}' for x in t)}")
        fs = sorted(((best_with_first(m, sp)[0], sp) for sp in splits(m)), reverse=True)
        print(f"   by first split (top 14): " + ", ".join(f"{sp} {val}" for val, sp in fs[:14]))

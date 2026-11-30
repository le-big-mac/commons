"""agent3, 30 November 2026: a copy of round19/t18/srch18.py (the eighteen-element text's author's search) with ONE addition, the
argument lift7=1: with KIND seed and a modulus n = 7*n0, every start is the seed times 7 (so that its residues modulo n0 are
those of the seed up to the unit 7) with a random residue modulo 7 for each distinct element, and the only move is a shift of an
element (nine times in ten with an equal element) by a multiple of n/7.  So the search runs over the lifts of ONE multiset to seven
times its modulus.  Everything else is the author's, word for word; its own head follows.

T18's search: annealing for multisets of M elements on odd moduli with many bad signings.
The method's shape (a hash value for every signing with first sign + and every divisor, changed in place when
elements move; annealing with a geometric schedule; the moves 'random residue', 'congruent to another element modulo
a divisor', 'shift by a multiple of n/p', 'copy another element', 'an equal element moves along') is that of
eighteen/srchm.py, which is T14's author's.  New here: (a) the hash values come from lib18's tensor form, so that
moduli with 11, 13, 25, 49, 243 cost no large matrices; (b) two moves on ONE prime power q exactly dividing n: the
element's residue modulo q is redrawn, or copied from another element, the residues at the other primes kept;
(c) a move of a whole class: all elements congruent to B[i] modulo a prime power q are shifted by one multiple of
n/p' for another prime p' ; (d) starts with a prescribed first split (class sizes modulo 3), kept through the run if
HOLD is 1 (moves that change a residue modulo 3 are then not proposed); (e) starts of single random elements.
Every record at or above BEAT is recounted exactly by lib18.count.
usage: srch18.py M SEED SECONDS STEPS BEAT KIND HOLD MOD [MOD ...] [seed=n:b1,...]
   KIND: pairs | rand | seed | split:a,b,c[:pairs|:rand]
   tscale=x multiplies both temperatures (added after the first round: a seed is otherwise lost at once)"""
import sys, time, random
import numpy as np
import lib18
m, seed, secs, STEPS, BEAT, kind, HOLD = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6], int(sys.argv[7])
MODS = [int(x) for x in sys.argv[8:] if '=' not in x]
SEEDB = None
for x in sys.argv[8:]:
    if x.startswith('seed='):
        a, b = x[5:].split(':'); SEEDB = (int(a), [int(t) for t in b.split(',')]); assert len(SEEDB[1]) == m
rng = random.Random(seed); nrng = np.random.default_rng(seed)
LIFT7 = any(x == 'lift7=1' for x in sys.argv[8:])
A = lib18.signs(m)
W = {}
def weights(n):
    if n not in W:
        divs = lib18.divisors(n); w = np.zeros((n, len(divs)), dtype=np.int64); bb = np.arange(n)
        for k, d in enumerate(divs):
            if d == 1: w[:, k] = 1; continue
            pf = lib18.ppfac(d)
            T = nrng.integers(1, 1 << 30, size=[q - q // p for p, q in pf], dtype=np.int64)
            for i, (p, q) in enumerate(pf):
                T = np.moveaxis(np.tensordot(lib18.Rq(p, q), T, axes=([1], [i])), 0, i)
            w[:, k] = T[tuple(bb % q for p, q in pf)]
        W[n] = (divs, w)
    return W[n]
def full(B, n):
    divs, w = weights(n)
    return A.astype(np.int64) @ w[np.array(B) % n]
def cnt(h): return 2 * int((h == 0).any(axis=1).sum())
def start(n):
    if kind == 'seed':
        n0, B0 = SEEDB; f = n // n0 if n % n0 == 0 else 1; B = [(b * f) % n for b in B0]
        if LIFT7:
            assert f == 7 and n0 % 7 != 0
            sh = {b: (n // 7) * rng.randrange(7) for b in set(B)}
            return [(b + sh[b]) % n for b in B]
        if f > 1:
            # spread: add random multiples of n0 times a unit so that the new primes see different residues, pairs kept
            new = {}
            for b in set(B): new[b] = (b + n0 * 0) % n
            B = [new[b] for b in B]
        for _ in range(rng.randint(1, 4)): B[rng.randrange(m)] = rng.randrange(n)
        return B
    if kind.startswith('split'):
        parts = kind.split(':'); sizes = [int(t) for t in parts[1].split(',')]; assert sum(sizes) == m
        pr = len(parts) < 3 or parts[2] == 'pairs'; B = []
        for c, s in enumerate(sizes):
            if pr and s % 2 == 0:
                for _ in range(s // 2):
                    x = 3 * rng.randrange(n // 3) + c; B += [x, x]
            else: B += [3 * rng.randrange(n // 3) + c for _ in range(s)]
        return B
    if kind == 'rand': return [rng.randrange(n) for _ in range(m)]
    P = [rng.randrange(n) for _ in range(m // 2)]; return [x for x in P for _ in range(2)]
pairish = kind == 'pairs' or (kind.startswith('split') and not kind.endswith('rand'))
t0 = time.time(); best = {}; record = 0; evals = 0; starts = 0; hist = {}; bysplit = {}
TSCALE = 1.0
for x in sys.argv[8:]:
    if x.startswith('tscale='): TSCALE = float(x[7:])
T0, T1 = TSCALE * 14.0 * 2 ** ((m - 14) / 2), TSCALE * 0.7 * 2 ** ((m - 14) / 2)
while time.time() - t0 < secs:
    n = rng.choice(MODS); divs, w = weights(n); pdivs = [d for d in divs if d > 1]
    pf = lib18.ppfac(n); primes = [p for p, q in pf]
    B = start(n); h = full(B, n); cur = cnt(h); starts += 1; runbest = cur
    for step in range(STEPS):
        if step % 200 == 0 and time.time() - t0 > secs: break
        T = T0 * (T1 / T0) ** (step / STEPS)
        i = rng.randrange(m); r = rng.random(); move = [i]; news = None
        mates = [j for j in range(m) if j != i and B[j] == B[i]]
        if LIFT7: new = (B[i] + (n // 7) * rng.randrange(1, 7)) % n
        elif r < 0.15: new = rng.randrange(n)
        elif r < 0.30:
            d = rng.choice(pdivs); j = rng.randrange(m); new = (B[j] + d * rng.randrange(n // d)) % n
        elif r < 0.50:
            p = rng.choice(primes); new = (B[i] + (n // p) * rng.randrange(1, p)) % n
        elif r < 0.65:
            p, q = rng.choice(pf); new = (B[i] + (n // q) * rng.randrange(1, q)) % n
        elif r < 0.80:
            p, q = rng.choice(pf); j = rng.randrange(m); u = (n // q) * pow(n // q, -1, q) % n
            new = (B[i] + u * (B[j] - B[i])) % n
        elif r < 0.90:
            j = rng.randrange(m); new = B[j]
        else:
            if len(pf) < 2: continue
            p, q = rng.choice(pf); qq = q // (p ** rng.randrange(0, 3)) if q > p else q
            qq = max(qq, p); p2 = rng.choice([x for x in primes if x != p]); sh = (n // p2) * rng.randrange(1, p2)
            move = [j for j in range(m) if (B[j] - B[i]) % qq == 0]
            if len(move) == m: continue
            news = [(B[j] + sh) % n for j in move]
        if news is None:
            if new == B[i]: continue
            if mates and rng.random() < (0.9 if pairish else 0.5): move.append(mates[0])
            news = [new] * len(move)
        if HOLD and any((x - B[j]) % 3 for j, x in zip(move, news)): continue
        h2 = h.copy()
        if len(move) == 1 or (all(B[j] == B[move[0]] for j in move) and all(x == news[0] for x in news)):
            delta = w[news[0]] - w[B[move[0]]]
            h2 += (A[:, move].sum(axis=1, dtype=np.int64))[:, None] * delta[None, :]
        else:
            for j, x in zip(move, news): h2 += A[:, j].astype(np.int64)[:, None] * (w[x] - w[B[j]])[None, :]
        c = cnt(h2); evals += 1
        if c >= cur or rng.random() < np.exp((c - cur) / T):
            for j, x in zip(move, news): B[j] = x
            h, cur = h2, c
            if cur > runbest: runbest = cur
            sp = lib18.classes(B, 3)
            if cur > bysplit.get(sp, (0,))[0]: bysplit[sp] = (cur, n, sorted(B))
            if cur > best.get(n, (0,))[0]: best[n] = (cur, sorted(B))
            if cur > record:
                record = cur
                if cur >= BEAT:
                    ex = lib18.count(B, n)
                    print('%.0f s: record %d on Z_%d: %s  exact recount %d %s' % (time.time() - t0, cur, n, sorted(B), ex, 'EQUAL' if ex == cur else 'DIFFERENT'), flush=True)
    chk = cnt(full(B, n))
    if chk != cur: print('INCONSISTENT state at the end of a start: %d against %d' % (chk, cur), flush=True)
    hist[(n, runbest)] = hist.get((n, runbest), 0) + 1
print('M %d kind %s hold %d seed %d: starts %d, counts %d, seconds %.0f; best per modulus:' % (m, kind, HOLD, seed, starts, evals, time.time() - t0))
for n in sorted(best):
    ex, det = lib18.count(best[n][1], n, detail=True)
    print('   Z_%d: %d (exact recount %d)  %s  %s  classes mod 3 %s' % (n, best[n][0], ex, best[n][1], det, lib18.classes(best[n][1], 3)))
print('best per first split (hash counts): ' + '; '.join('%s: %d on Z_%d %s' % (sp, c, n, B) for sp, (c, n, B) in sorted(bysplit.items(), key=lambda t: -t[1][0])[:12]))
print('best count of each start, by modulus: ' + '; '.join('Z_%d %d: %d starts' % (n, c, k) for (n, c), k in sorted(hist.items())))
print('RECORD: %d of %d (the count to beat was %d)' % (record, 2 ** m, BEAT))

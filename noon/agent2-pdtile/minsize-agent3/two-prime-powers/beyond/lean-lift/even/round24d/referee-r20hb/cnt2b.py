"""Referee r20hb, second look: Statement 10 (a), (b), (c) at the SECOND level of 5 (i = 2), with cnt2.analyse (unchanged).
B lies in one class modulo 5, is heavy modulo 25 with one of the four lists whose A has a class of ten or more,
P u P' is a class of four modulo 25; the large class is spread modulo 125 (a third level of 5) by modes; the residues
modulo 7 follow the structure of Fact T'', the record's structure ((4,4,4,4,4,2,2) with P u P' one class of four), or chance.
Moduli 2625 = 3 125 7 and 28875 = 3 125 7 11.
usage: cnt2b.py SEED SECONDS"""
import sys, time, random
import cnt2
from cnt2 import analyse, crt
from cntref import classes5
BL = [(10,4,4,4,2), (12,4,4,2,2), (10,4,6,2,2), (14,4,2,2,2)]      # class 0 the large one, class 1 the class of four

def fam(rng):
    n = rng.choice([2625, 2625, 28875]); s = rng.choice(BL)
    counts = list(s); counts[1] -= 4
    cls = [c for c in range(5) for _ in range(counts[c])] + [1, 1, 1, 1]
    lift = [0] * 24
    big = [k for k in range(20) if cls[k] == 0]
    mode = rng.choice(['pairs', 'pairs', 'six', 'rand', 'same'])
    if mode == 'pairs': ts = [(k // 2) % 5 for k in range(len(big))]
    elif mode == 'six': ts = [0] * (len(big) - 4) + [1, 2, 3, 4]
    elif mode == 'rand': ts = [rng.randrange(5) for _ in big]
    else: ts = [0] * len(big)
    for kk, t in zip(big, ts): lift[kk] = t
    for c in (2, 3, 4):
        m = rng.choice(['same', 'rand'])
        for kk in range(20):
            if cls[kk] == c: lift[kk] = 0 if m == 'same' else rng.randrange(5)
    pm = rng.choice(['same', 'same', 'PneP2', 'split', 'rand'])
    lift[20:24] = [0, 0, 0, 0] if pm == 'same' else [0, 0, 1, 1] if pm == 'PneP2' else [0, 1, 0, 1] if pm == 'split' else [rng.randrange(5) for _ in range(4)]
    m7 = rng.choice(['tpp', 'record', 'rand'])
    r7 = [0] * 24
    if m7 == 'tpp':
        if len(big) == 14:
            for pos, kk in enumerate(big): r7[kk] = pos // 2
        else:
            for pos, kk in enumerate(big): r7[kk] = 1 + (pos // 2) % 6
    elif m7 == 'record':
        order = list(range(10)); rng.shuffle(order)
        cl7 = [1, 1, 2, 2, 3, 3, 4, 4, 5, 6]                        # pairs of C: classes 1..4 four each, 5 and 6 two each; P u P' the class 0
        for pos, pr in enumerate(order): r7[2 * pr] = r7[2 * pr + 1] = cl7[pos]
    else: r7 = [rng.randrange(7) for _ in range(24)]
    r11 = [(k // 2) % 11 for k in range(24)] if rng.random() < 0.5 else [rng.randrange(11) for _ in range(24)]
    mods = [3, 125, 7] + ([11] if n % 11 == 0 else [])
    B = []
    for k in range(24):
        res = [0 if k < 20 else 1 if k < 22 else 2, 2 + 5 * cls[k] + 25 * lift[k], r7[k]] + ([r11[k]] if n % 11 == 0 else [])
        B.append(crt(res, mods))
    return 'level 2 %s big class %s, pairs %s, 7 %s' % (s, mode, pm, m7), n, B[:20], B[20:22], B[22:]

if __name__ == '__main__':
    seed = int(sys.argv[1]); limit = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time(); done = 0; nf = 0; seen = set(); via = 0; taus = 0; big = {}; hi = 0
    while time.time() - t0 < limit:
        name, n, Cl, P, P2 = fam(rng)
        key = (n, tuple(Cl), tuple(P), tuple(P2))
        if key in seen: continue
        seen.add(key)
        assert classes5(Cl + P + P2, n)[0] == 2
        nS, bound, fails, res = analyse('lvl2-%d %s' % (done, name), n, Cl, P, P2)
        done += 1; nf += len(fails) > 0; via += res['A']['viaT2'] > 0; taus += res['A']['Exc0'] > 0
        lB = classes5(Cl + P + P2, n)[1]; big[lB] = max(big.get(lB, (0, 0)), (nS, bound))
    print('SUMMARY lvl2: %d multisets (each over all 16777216 signings), heavy at the second level of 5; with a failed clause: %d; with a signing of S whose eta is in the set of Fact T\'\' and outside A(A): %d; with a signing of S that has tau = 0: %d; largest |S| by list (with the bound): %s; %d s' % (
        done, nf, via, taus, sorted(big.items()), time.time() - t0))

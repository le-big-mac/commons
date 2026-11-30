# Referee: the four structures of 11 in the case "type (11) against 7^(l_1)" of Lemma U16, and the structure
# (4,1^12) of 13: for EVERY placing of the sixteen elements modulo 5 (up to the order inside a class of 11 or 13,
# and up to a shift modulo 5), all signings outside sum 0, by their least bad divisor, with their sums.
# usage: s11exh.py PART SECONDS
import sys, time, itertools
from collections import Counter as Cnt
import numpy as np
from cyc16b import Counter, crt_combine

PART = sys.argv[1]
SECS = float(sys.argv[2])
t0 = time.time()
cwr = itertools.combinations_with_replacement


def run(name, n, mods, blocks, fixed_res):
    # blocks: list of block sizes; elements of one block are interchangeable (same residues at the other primes);
    # fixed_res: for every element the residues at the moduli other than 5 (list of tuples, in order of mods[1:])
    C = Counter(n, 16, seed=n)
    sig = C.sig.ravel()
    darr = np.array(C.divs)
    stats = Cnt()
    sums = {}
    nms = 0
    done = True
    # the last block's first choice is fixed up to a shift: we fix the residue pattern by requiring that the
    # least residue used by the first block is 0
    choices = [list(cwr(range(5), s)) for s in blocks]
    for combo in itertools.product(*choices):
        if min(combo[0]) != 0:
            continue
        r5 = [x for c in combo for x in c]
        A = [crt_combine([r5[i]] + list(fixed_res[i]), mods) for i in range(16)]
        bad = C.bad(A, True).reshape(len(C.divs), -1)
        nms += 1
        m = bad.any(0) & (sig != 0)
        if m.any():
            cols = np.nonzero(m)[0]
            Bm = bad[:, cols]
            least = darr[Bm.argmax(0)]
            for k, d in enumerate(C.divs):
                sel = Bm[k]
                if sel.any() and (d % least[sel] != 0).any():
                    print('  FAIL U16', A)
            for g in set(int(x) for x in least):
                ss = sums.setdefault(g, Cnt())
                for x in sig[cols][least == g]:
                    ss[abs(int(x))] += 1
            stats['multisets with a signing outside sum 0'] += 1
        if time.time() - t0 > SECS:
            done = False
            break
    print('%s on Z_%d: %d placings modulo 5%s; %s' % (name, n, nms, '' if done else ' (STOPPED BY THE CLOCK)', dict(stats)))
    for g in sorted(sums):
        print('    least divisor %d: absolute sums (sum: signings, half count) %s' % (g, sorted(sums[g].items())))
    sys.stdout.flush()


if PART == 'a':
    # ((6,1^10); 0) of 11 on Z_55: the six in class 0 modulo 11, the ten single elements in classes 1..10:
    # the single elements are different elements of the structure but any permutation of the classes of 11 keeps
    # badness at 55 only by (F1); so here every single element gets its own residue modulo 5 (5^10 placings would be
    # too many): the ten are taken as a multiset of residues, placed on the classes 1..10 in order.
    run('((6,1^10); 0) of 11', 55, [5, 11], [6, 10], [(0,)] * 6 + [(i,) for i in range(1, 11)])
if PART == 'b':
    run('((4,3,1^9); 0) of 11', 55, [5, 11], [4, 3, 9], [(0,)] * 4 + [(1,)] * 3 + [(i,) for i in range(2, 11)])
if PART == 'c':
    # ((4,1^10); 2) of 11 on Z_605: first digit of 11 is 0 for the fourteen, 1 for the two; second digit: 0 for the four,
    # 1..10 for the single elements, 0 for the two (one subclass)
    res = [(0 + 11 * 0,)] * 4 + [(0 + 11 * i,) for i in range(1, 11)] + [(1 + 11 * 0,)] * 2
    run('((4,1^10); 2) of 11', 605, [5, 121], [4, 10, 2], res)
if PART == 'd':
    res = [(0 + 11 * i,) for i in range(11)] + [(1,)] * 5
    run('((1^11); 5) of 11', 605, [5, 121], [11, 5], res)
if PART == 'e':
    run('((4,1^12); 0) of 13', 65, [5, 13], [4, 12], [(0,)] * 4 + [(i,) for i in range(1, 13)])
if PART == 'f':
    # the other lists of class sizes of 11 with eleven occupied classes, on Z_55: random placings modulo 5
    import random
    rng = random.Random(5)
    C = Counter(55, 16, seed=555)
    sig = C.sig.ravel()
    darr = np.array(C.divs)
    structs = [(5, 2) + (1,) * 9, (4, 2, 2) + (1,) * 8, (3, 3, 2) + (1,) * 8, (3, 2, 2, 2) + (1,) * 7, (2,) * 5 + (1,) * 6,
               (6,) + (1,) * 10, (4, 3) + (1,) * 9]
    for stc in structs:
        tend = time.time() + SECS / len(structs)
        least_cnt = Cnt()
        nms = 0
        while time.time() < tend:
            r11 = [i for i, s in enumerate(stc) for _ in range(s)]
            mode = rng.random()
            if mode < 0.5:
                # the single elements on one residue modulo 5, the others free
                r5 = [rng.randrange(5) if stc[c] > 1 else 0 for c in r11]
            elif mode < 0.8:
                vals = rng.sample(range(5), 2)
                r5 = [rng.randrange(5) if stc[c] > 1 else rng.choice(vals) for c in r11]
            else:
                r5 = [rng.randrange(5) for c in r11]
            A = [crt_combine([r5[i], r11[i]], [5, 11]) for i in range(16)]
            bad = C.bad(A, True).reshape(len(C.divs), -1)
            nms += 1
            m = bad.any(0) & (sig != 0)
            if m.any():
                cols = np.nonzero(m)[0]
                least = darr[bad[:, cols].argmax(0)]
                for g, s in zip(least, sig[cols]):
                    least_cnt[(int(g), abs(int(s)))] += 1
        print('%s of 11 on Z_55: %d random placings modulo 5; (least divisor, absolute sum): signings, half count: %s' % (
            stc, nms, sorted(least_cnt.items())))

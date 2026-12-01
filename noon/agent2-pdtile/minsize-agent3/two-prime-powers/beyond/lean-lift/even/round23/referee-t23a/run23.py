# Referee t23a: second runner (the families of gen23.py and the family "alls3"), with compare2:
# T23's clauses (failures), and apart from them K23's (X3), (X4), the remark of K23's (A3) (other).
import sys, time, random, itertools
import numpy as np
from ex23 import MS
from pred23 import compare2, single_structure
import gen23
from gen23 import FAMS, build, p_spec, ALL, M

def alls3_bases(rng):
    """fixed structures at 11 and 13 (the situations (e1), (e2), (f1), (f2), and the two empty non-standard ways);
    S_5, S_7 drawn once; S_3 runs over all 253 pairs"""
    out = []
    for name in ('e1', 'e2', 'f1', 'f2', 'A', 'C', 'e1-level2', 'f2-deep'):
        perm = rng.sample(ALL, M)
        sp = {}
        if name in ('e1', 'e1-level2'):
            T = perm[:11]; S13 = perm[11:]
            sp[13] = ('s', [T] + [[b] for b in S13])
            g = ('s', [S13, T[:2]] + [[b] for b in T[2:]])
            sp[11] = g if name == 'e1' else ('s', [g])
        elif name == 'e2':
            T = perm[:10]; T2 = perm[10:12]; S13 = perm[12:]
            sp[13] = ('s', [T, T2] + [[b] for b in S13])
            sp[11] = ('s', [S13 + T2] + [[b] for b in T])
        elif name == 'f1':
            sp[11] = ('s', [('s', [perm[:2]] + [[b] for b in perm[2:12]]), ('s', [[b] for b in perm[12:]])])
        elif name in ('f2', 'f2-deep'):
            sp[11] = ('s', [perm[:3]] + [perm[3+2*i:5+2*i] for i in range(10)])
        elif name == 'A':
            sp[11] = ('s', [('s', [[b] for b in perm[:11]]), ('s', [[b] for b in perm[11:22]]), [perm[22]]])
        elif name == 'C':
            sp[11] = ('s', [('s', [perm[2*i:2*i+2] for i in range(11)]), [perm[22]]])
        S5 = sorted(rng.sample(ALL, 4)); S7 = sorted(rng.sample(ALL, 6))
        out.append((name, sp, S5, S7))
    return out

def run_alls3(seed, limit):
    rng = random.Random(seed)
    t0 = time.time(); n = 0; nf = 0; no = 0; notes = {}; kinds = {}; exs = {}
    for name, sp, S5, S7 in alls3_bases(rng):
        for S3 in itertools.combinations(ALL, 2):
            if time.time() - t0 > limit: break
            S = {3: list(S3), 5: S5, 7: S7}
            sp2 = dict(sp)
            for p in (3, 5, 7): sp2[p] = p_spec(p, S[p], rng)
            B = build(sp2, rng)
            if name == 'f2-deep': B.k[11] += 1
            D, X, fails, other, ex = compare2(B)
            n += 1; kinds[name] = kinds.get(name, 0) + 1
            for x in D['notes']: notes[name + ':' + x] = notes.get(name + ':' + x, 0) + 1
            for k, v in ex.items():
                if v: exs[name + ':' + k] = exs.get(name + ':' + k, 0) + 1
            if fails:
                nf += 1; print('FAILURE', name, B.integers(), 'S', S, fails); sys.stdout.flush()
            if other:
                no += 1; print('OTHER', name, B.integers(), 'S', S, other); sys.stdout.flush()
            if len(X['Bad']) > 947100: print('MORE THAN 947100', len(X['Bad']), B.integers())
    print('family alls3 seed', seed, ': multisets counted', n, '; failures of T23\'s clauses', nf, '; failures of the other statements', no)
    print('  by base', kinds)
    print('  situations predicted (base:situation)', dict(sorted(notes.items())))
    print('  extras (base: X in W / X kind / NL = multisets with a signing at a non-live exponent above a_q)', dict(sorted(exs.items())))
    print('  seconds %.0f' % (time.time() - t0))

def run_family(fam, seed, limit):
    rng = random.Random(seed*1000003 + sum(map(ord, fam)))
    t0 = time.time()
    n = 0; nf = 0; no = 0; kinds = {}; notes = {}; infos = {}; best = 0; skipped = 0; exs = {}; bestX = {}
    zne = {q: 0 for q in (11, 13, 17, 19, 23)}; ndisj = 0; ntwo = 0; deep = {3: 0, 5: 0, 7: 0}; lev2 = {3: 0, 5: 0, 7: 0}
    while time.time() - t0 < limit:
        try:
            B, kind = FAMS[fam](rng)
        except AssertionError:
            skipped += 1; continue
        if any(single_structure(B, p) is None for p in (3, 5, 7)):
            skipped += 1; continue
        nd = 1
        for p, k in B.k.items(): nd *= k+1
        if nd > 3000: skipped += 1; continue
        D, X, fails, other, ex = compare2(B)
        n += 1
        kinds[kind] = kinds.get(kind, 0) + 1
        for x in D['notes']: notes[x] = notes.get(x, 0) + 1
        for k, v in ex.items():
            if v: exs[k] = exs.get(k, 0) + 1
        for q, s in D['info'].items():
            key = '%d %s' % (q, s.split(' level')[0] if s.startswith('not') else s.split(' ')[0])
            infos[key] = infos.get(key, 0) + 1
        for q in zne:
            if len(X['Z'][q]): zne[q] += 1
        for p in (3, 5, 7):
            if B.k[p] > D['lev'][p]: deep[p] += 1
            if D['lev'][p] > 1: lev2[p] += 1
        if D['disj']: ndisj += 1
        if len(B.live_levels(11)) == 2: ntwo += 1
        nb = len(X['Bad']); best = max(best, nb)
        if ex.get('X kind'): bestX[ex['X kind']] = max(bestX.get(ex['X kind'], 0), nb)
        if nb > 947100: print('MORE THAN 947100:', nb, B.integers()); sys.stdout.flush()
        if fails:
            nf += 1; print('FAILURE', kind, B.integers(), 'S', D['S'], 'levels', D['lev'], 'info', D['info'], fails); sys.stdout.flush()
        if other:
            no += 1; print('OTHER', kind, B.integers(), 'S', D['S'], 'info', D['info'], other); sys.stdout.flush()
    print('family', fam, 'seed', seed, ': multisets counted', n, '; not built', skipped, '; failures of T23\'s clauses', nf, '; failures of the other statements', no)
    print('  by kind', dict(sorted(kinds.items())))
    print('  situations predicted', notes, '; structures', dict(sorted(infos.items())))
    print('  exact Z_q nonempty in', zne, '; S_3, S_5, S_7 pairwise disjoint in', ndisj, '; two live levels of 11 in', ntwo,
          '; i_p = 2 in', lev2, '; a level of p above i_p in the modulus in', deep)
    print('  extras', dict(sorted(exs.items())))
    print('  largest exact count', best, '; largest among the multisets with X_13 not empty, by situation:', bestX, '; seconds %.0f' % (time.time() - t0))

if __name__ == '__main__':
    fam = sys.argv[1]; seed = int(sys.argv[2]); limit = float(sys.argv[3])
    if fam == 'alls3': run_alls3(seed, limit)
    elif fam == 'edeep':
        gen23.DEEP13 = True; print('family e with the level of 13 at level 2 in three of ten'); run_family('e', seed, limit)
    else: run_family(fam, seed, limit)

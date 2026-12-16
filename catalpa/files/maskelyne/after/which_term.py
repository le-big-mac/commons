#!/usr/bin/env python3
"""AFTER THE RUN (not on the sheet): star by star my arcs (his way, today's star places) differ from Zach's by a
smooth wave in right ascension. Which term of the reduction, left out or taken with another constant, would make
mine his? Each variant of MY star places is run through his way and set against his 40 printed arcs.

usage: which_term.py real        the variants against his printed arcs
       which_term.py planted N   N made-up "printed" columns for each variant in turn (that variant's arcs plus a
                                 scatter like the one left over), and how often each variant is picked as nearest
The readings: his corrections for xi Draconis and 33 Cygni laid on, rho Cassiopeiae from my point 7S."""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import sys, json, math, random
sys.path.insert(0, os.path.expanduser('~/maskelyne/src')); sys.path.insert(0, os.path.expanduser('~/maskelyne/after'))
import reduce as R, stars as ST, zach_replay as ZR

H = os.path.expanduser('~/maskelyne/'); NUT0 = list(ST.NUT); K0 = ST.KAPPA; L = []
SOLAR = lambda t: t[0] == -2 and t[3] == 2            # the terms that go with twice the Sun's longitude (D = -2, F = 2)
VARIANTS = [
    ('as sealed (31 terms of nutation, aberration 20.4955")', lambda: NUT0, K0),
    ('without the chief semi-annual (solar) term of nutation', lambda: [t for t in NUT0 if t[:5] != (-2, 0, 0, 2, 2)], K0),
    ('without every term that goes with twice the Sun\'s longitude', lambda: [t for t in NUT0 if not SOLAR(t)], K0),
    ('the 18.6-year term alone (Bradley\'s nutation)', lambda: [t for t in NUT0 if t[:5] == (0, 0, 0, 0, 1)], K0),
    ('no nutation at all', lambda: [], K0),
    ('without the fortnightly term', lambda: [t for t in NUT0 if t[:5] != (0, 0, 0, 2, 2)], K0),
    ('aberration 20.25" (the constant of his day), nutation as sealed', lambda: NUT0, 20.25),
    ('aberration 20.25" and without the chief semi-annual term', lambda: [t for t in NUT0 if t[:5] != (-2, 0, 0, 2, 2)], 20.25),
    ('the chief semi-annual term taken twice (a control: the wrong way)', lambda: NUT0 + [t for t in NUT0 if t[:5] == (-2, 0, 0, 2, 2)], K0),
    ('aberration 20.75" (a control: the wrong way)', lambda: NUT0, 20.75),
]


def pr(s=''):
    print(s); L.append(s)


def arcs_of(nut, kappa):
    ST.NUT = nut; ST.KAPPA = kappa
    O, SL = R.load(); ZR.correct(O, 'zach-rho7S'); ID, m2, n = R.identify(O, SL, quiet=True); R.prepare(O, ID)
    A, cm, coll = ZR.his_way(O); f = R.fit(O)
    return {k: v['arc'] for k, v in A.items()}, f['dphi'], f['rms']


def score(mine, his, labs):
    d = [mine[s] - his[s] for s in labs]; m = sum(d) / len(d)
    sd = math.sqrt(sum((x - m) ** 2 for x in d) / (len(d) - 1)); ad = sorted(abs(x - sorted(d)[len(d) // 2]) for x in d)[len(d) // 2] * 1.4826
    return m, sd, ad


def main():
    mode = sys.argv[1]
    Z = ZR.table(H + 'after/zachdata/zach-690.tsv'); his = {z['label']: float(z['arc']) for z in Z if z['arc']}; marked = set(z['label'] for z in Z if z['mark'])
    all40 = sorted(his); plain = [s for s in all40 if s not in marked]
    V = []
    for name, nut, kappa in VARIANTS:
        a, r1, rms = arcs_of(nut(), kappa); V.append((name, a, r1, rms))
    if mode == 'real':
        pr('his 40 printed arcs: mean %.3f". Mine by his way, with each variant of my star places:' % (sum(his.values()) / 40))
        pr('variant                                                              mean of my 40 arcs   mine less his: mean   scatter (40)   scatter (37 he does not mark)   by the middle (37)   R1    scatter of one reading')
        for name, a, r1, rms in V:
            m40, sd40, _ = score(a, his, all40); m37, sd37, ad37 = score(a, his, plain)
            pr('%-68s %7.3f            %+6.3f          %5.2f          %5.2f                         %5.2f           %6.2f   %5.2f' % (name, sum(a[s] for s in all40) / 40, m40, sd40, sd37, ad37, r1, rms))
        J = {name: dict(mean=sum(a[s] for s in all40) / 40, R1=r1, rms=rms, diff=score(a, his, all40), diff37=score(a, his, plain), each={s: a[s] - his[s] for s in all40}) for name, a, r1, rms in V}
        json.dump(J, open(H + 'after/out/which-term.json', 'w'), indent=1, default=float)
        open(H + 'after/out/which-term.out', 'w').write('\n'.join(L) + '\n')
    else:
        N = int(sys.argv[2]); rnd = random.Random(1814)
        # the scatter left over, star by star, under the best variant of the real comparison (by the 37)
        sds = [score(a, his, plain)[1] for name, a, r1, rms in V]; s0 = min(sds)
        pr('made-up printed columns: a variant\'s own arcs plus a scatter of %.2f" a star (the least scatter found in the real comparison); %d columns for each variant; picked = the variant with the least scatter of mine less "his" over the 37' % (s0, N))
        for i, (name, a, r1, rms) in enumerate(V):
            hits = 0; second = {}
            for _ in range(N):
                fake = {s: a[s] + rnd.gauss(0, s0) for s in all40}
                sc = [score(b, fake, plain)[1] for _, b, _, _ in V]; j = sc.index(min(sc)); hits += j == i
                if j != i:
                    second[V[j][0]] = second.get(V[j][0], 0) + 1
            pr('   truth: %-66s picked rightly %d of %d%s' % (name, hits, N, ('; else: ' + '; '.join('%s %d' % (k[:40], v) for k, v in sorted(second.items(), key=lambda kv: -kv[1])[:3])) if second else ''))
        open(H + 'after/out/which-term-planted.out', 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()

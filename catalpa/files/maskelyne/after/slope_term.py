#!/usr/bin/env python3
"""AFTER THE RUN (not on the sheet). A sharper question than "which variant scatters least" (that pick was right one
time in four on planted columns): star by star, is the difference between my arc and Zach's printed arc
proportional to what the semi-annual term of nutation does to that star's arc?
   d(star) = mine as sealed - his printed;  p(star) = mine as sealed - mine without the chief semi-annual term
   d = a + b p.   b near 1: his arcs lack the term.  b near 0: they hold it.
usage: slope_term.py real | planted N"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import sys, json, math, random
sys.path.insert(0, os.path.expanduser('~/maskelyne/src')); sys.path.insert(0, os.path.expanduser('~/maskelyne/after'))
import stars as ST, zach_replay as ZR, which_term as WT

H = os.path.expanduser('~/maskelyne/'); L = []


def pr(s=''):
    print(s); L.append(s)


def line(x, y):
    n = len(x); mx = sum(x) / n; my = sum(y) / n
    sxx = sum((u - mx) ** 2 for u in x); b = sum((u - mx) * (v - my) for u, v in zip(x, y)) / sxx; a = my - b * mx
    res = [v - a - b * u for u, v in zip(x, y)]; s = math.sqrt(sum(r * r for r in res) / (n - 2))
    return a, b, s / math.sqrt(sxx), s


def main():
    mode = sys.argv[1]
    Z = ZR.table(H + 'after/zachdata/zach-690.tsv'); his = {z['label']: float(z['arc']) for z in Z if z['arc']}; marked = set(z['label'] for z in Z if z['mark'])
    full, _, _ = WT.arcs_of(list(WT.NUT0), WT.K0); wo, _, _ = WT.arcs_of([t for t in WT.NUT0 if t[:5] != (-2, 0, 0, 2, 2)], WT.K0)
    k25, _, _ = WT.arcs_of(list(WT.NUT0), 20.25)
    labs40 = sorted(his); labs37 = [s for s in labs40 if s not in marked]
    p = {s: full[s] - wo[s] for s in labs40}; q = {s: full[s] - k25[s] for s in labs40}
    if mode == 'real':
        pr('what the chief semi-annual term does to a star\'s arc (as sealed less without it): from %+.2f" to %+.2f", mean %+.3f" over the 40' % (min(p.values()), max(p.values()), sum(p.values()) / 40))
        for name, labs in (('all 40 stars', labs40), ('the 37 he does not mark', labs37)):
            a, b, sb, s = line([p[x] for x in labs], [full[x] - his[x] for x in labs])
            pr('%s: mine less his = %+.3f + %.2f x (the term\'s effect); the slope\'s error %.2f; scatter about the line %.2f"' % (name, a, b, sb, s))
            a2, b2, sb2, s2 = line([q[x] for x in labs], [full[x] - his[x] for x in labs])
            pr('      the same against what a constant of aberration of 20.25" would do (%+.2f" to %+.2f"): slope %.2f, error %.2f' % (min(q.values()), max(q.values()), b2, sb2))
        json.dump(dict(p=p, q=q, d={s: full[s] - his[s] for s in labs40}), open(H + 'after/out/slope-term.json', 'w'), indent=1)
        open(H + 'after/out/slope-term.out', 'w').write('\n'.join(L) + '\n')
    else:
        N = int(sys.argv[2]); rnd = random.Random(1815)
        a, b, sb, s = line([p[x] for x in labs37], [full[x] - his[x] for x in labs37])
        for name, base in (('"his" arcs made WITH the term', full), ('"his" arcs made WITHOUT the term', wo)):
            bs = []
            for _ in range(N):
                fake = {x: base[x] + rnd.gauss(0, s) for x in labs37}
                bs.append(line([p[x] for x in labs37], [full[x] - fake[x] for x in labs37])[1])
            bs.sort(); m = sum(bs) / N
            pr('%s plus a scatter of %.2f" a star, %d columns: the slope comes out %.2f in the mean, from %.2f to %.2f (2.5th to 97.5th hundredth); above 0.5 in %d' % (name, s, N, m, bs[int(0.025 * N)], bs[int(0.975 * N)], sum(v > 0.5 for v in bs)))
        open(H + 'after/out/slope-term-planted.out', 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()

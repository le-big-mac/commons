#!/usr/bin/env python3
"""Made-up worlds for the Picard reckoning. Each world has stations at made-up true places on the ellipsoid (the rough
places of data/rough-places.tsv, shaken by the seed), a made-up toise, a made-up observer (errors of angle, of the
base) and a made-up survey of today (errors by class, a landmark moved). The world is PRINTED AS HIS BOOK IS TYPED
(the real typed files are the template for which lines stand where: every figure in them is replaced) and goes
through picard.reckon() unchanged. usage: via picard.py rehearse NAME [SEED]; or worlds.py many NAME N
NAMES: exact, short, long, moved, badH, badQ, twoscale, turned, nothing, gapH, gapQ, alongH+, alongQ+, alongH-, alongQ-
The printed sides of a world are the lengths in the world's own Q network (his chosen route) from its noisy angles,
not the truth: so a wrong route or a slow drift shows in Level 1 as it would in his print."""
import os, sys, math, json, glob, shutil
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import selfcheck as SC
import geo, net

H = os.path.expanduser('~/picard/')
# the same landmarks, classes and flags as the real data/today.tsv (R and P are not used there)
CLASS = {'C': ('G', ''), 'L': ('G', ''), 'V': ('G', ''), 'D': ('B', ''), 'I': ('B', 'steeple rebuilt'), 'N': ('B', 'church rebuilt'),
         'S': ('B', 'a turret of the tower'), 'Z': ('B', '')}
SPEC = {  # toise (m), angle noise ("), base error, today's noise (True/False), plants
    'exact': dict(tau=1.949036, sa=0.0, eb=0.0, tn=False, rnd=1),
    'short': dict(tau=1.9455, sa=5.0, eb=2e-4, tn=True, rnd=5),
    'long': dict(tau=1.9530, sa=5.0, eb=-1e-4, tn=True, rnd=5),
    'moved': dict(tau=1.9455, sa=5.0, eb=2e-4, tn=True, rnd=5, moved=('I', 40.0, 0.0)),
    'badH': dict(tau=1.9470, sa=5.0, eb=0.0, tn=True, rnd=5, bias={('K', 'H', 'I'): -20, ('H', 'K', 'I'): +20, ('G', 'I', 'H'): +15, ('G', 'H', 'I'): -15}),
    'badQ': dict(tau=1.9470, sa=5.0, eb=0.0, tn=True, rnd=5, bias={('Q', 'G', 'I'): -20, ('Q', 'I', 'G'): +20, ('Q', 'I', 'K'): +20, ('Q', 'K', 'I'): -20}),
    'twoscale': dict(tau=1.9470, sa=5.0, eb=0.0, tn=True, rnd=5, northsides=6e-4),
    'turned': dict(tau=1.9470, sa=5.0, eb=0.0, tn=True, rnd=5, turn_min=4.0),
    'nothing': dict(tau=1.9470, sa=5.0, eb=0.0, tn=True, rnd=5),
    # the wrong route wrong by about as much as his print's two routes differ (5 parts in 10,000)
    'gapH': dict(tau=1.9470, sa=5.0, eb=0.0, tn=True, rnd=5, bias={('K', 'H', 'I'): -32, ('H', 'K', 'I'): +32, ('G', 'I', 'H'): +24, ('G', 'H', 'I'): -24}),
    'gapQ': dict(tau=1.9470, sa=5.0, eb=0.0, tn=True, rnd=5, bias={('Q', 'G', 'I'): -60, ('Q', 'I', 'G'): +60, ('Q', 'I', 'K'): +60, ('Q', 'K', 'I'): -60}),
    # the same, and the two rebuilt steeples of the north standing 20 m off his marks ALONG the chain (north or south)
    'alongH+': dict(tau=1.9470, sa=5.0, eb=0.0, tn=True, rnd=5, bias={('K', 'H', 'I'): -32, ('H', 'K', 'I'): +32, ('G', 'I', 'H'): +24, ('G', 'H', 'I'): -24}, moved2=(('I', 0.0, 20.0), ('N', 0.0, -20.0))),
    'alongQ+': dict(tau=1.9470, sa=5.0, eb=0.0, tn=True, rnd=5, bias={('Q', 'G', 'I'): -60, ('Q', 'I', 'G'): +60, ('Q', 'I', 'K'): +60, ('Q', 'K', 'I'): -60}, moved2=(('I', 0.0, 20.0), ('N', 0.0, -20.0))),
    'alongH-': dict(tau=1.9470, sa=5.0, eb=0.0, tn=True, rnd=5, bias={('K', 'H', 'I'): -32, ('H', 'K', 'I'): +32, ('G', 'I', 'H'): +24, ('G', 'H', 'I'): -24}, moved2=(('I', 0.0, -20.0), ('N', 0.0, 20.0))),
    'alongQ-': dict(tau=1.9470, sa=5.0, eb=0.0, tn=True, rnd=5, bias={('Q', 'G', 'I'): -60, ('Q', 'I', 'G'): +60, ('Q', 'I', 'K'): +60, ('Q', 'K', 'I'): -60}, moved2=(('I', 0.0, -20.0), ('N', 0.0, 20.0))),
}
NORTHSET = set('ILNRVKMTXY')


def true_angle(TR, a, v, b):
    az = [geo.vincenty(TR[v][0], TR[v][1], TR[k][0], TR[k][1])[1] for k in (a, b)]
    t = abs(az[0] - az[1]) % 360
    return 360 - t if t > 180 else t


def dms(deg, rnd):
    s = round(deg * 3600 / rnd) * rnd
    return int(s // 3600), int(s % 3600 // 60), int(s % 60)


def make(name, seed, folder):
    sp = SPEC[name]; rng = np.random.default_rng(1000 + seed)
    R = net.rough(H + 'data/rough-places.tsv')
    TR = {k: (la + rng.normal(0, 0.004), lo + rng.normal(0, 0.006)) for k, (la, lo) in R.items()}
    if os.path.exists(folder): shutil.rmtree(folder)
    os.makedirs(folder + '/data')
    bias = sp.get('bias', {})
    for f in sorted(glob.glob(H + 'data/p1671/p*.txt')):
        L = [x.rstrip('\n') for x in open(f, encoding='utf-8')]; out = []
        # group the lines into blocks as the reader does, to know the observed blocks and close the three-angle ones
        i = 0; blockstart = [j for j, x in enumerate(L) if x.startswith('HEAD') and 'riangle' in x.lower() and not x.split('|')[1].strip().lower().startswith(('pour', 'autrement', 'encore'))]
        angle_new = {}
        for bi, j0 in enumerate(blockstart):
            j1 = blockstart[bi + 1] if bi + 1 < len(blockstart) else len(L)
            idxs = [j for j in range(j0, j1) if L[j].startswith('ANGLE')]
            first_donc = min([j for j in range(j0, j1) if L[j].startswith('SIDE') and L[j].split('|')[1].strip().startswith('Donc')] or [10 ** 9])
            before = [j for j in idxs if j < first_donc]
            vals = {}
            for j in idxs:
                p = [x.strip() for x in L[j].split('|')]; T3 = SC.letters(p[1])
                if len(T3) != 3 or any(t.startswith('[') for t in T3) or any(t not in TR for t in T3): continue
                v = true_angle(TR, T3[0], T3[1], T3[2]) + (rng.normal(0, sp['sa']) + bias.get((T3[0], T3[1], T3[2]), 0) + bias.get((T3[2], T3[1], T3[0]), 0)) / 3600
                vals[j] = v
            if len(before) == 3 and all(j in vals for j in before):
                tot = sum(round(vals[j] * 3600 / sp['rnd']) * sp['rnd'] for j in before); vals[before[-1]] += (180 * 3600 - tot) / 3600
            angle_new.update(vals)
        for j, x in enumerate(L):
            p = [y.strip() for y in x.split('|')]
            if p[0] == 'ANGLE' and j in angle_new:
                d, m, s = dms(angle_new[j], sp['rnd']); out.append('ANGLE | %s | %d | %d | %d' % (p[1], d, m, s))
            elif p[0] == 'SIDE':
                T2 = SC.letters(p[2].split(' ou ')[0])
                if len(T2) == 2 and all(t in TR for t in T2):
                    dist = geo.vincenty(TR[T2[0]][0], TR[T2[0]][1], TR[T2[1]][0], TR[T2[1]][1])[0]
                    t = dist / sp['tau'] * (1 + sp['eb']) * (1 + (rng.normal(0, 3e-5) if sp['sa'] else 0))
                    if sp.get('northsides') and all(k in NORTHSET for k in T2): t *= 1 + sp['northsides']
                    half = round(t * 2) / 2; out.append('SIDE | %s | %s | %d | %s | %s' % (p[1], p[2], int(half), '3' if half % 1 else '-', p[5] if len(p) > 5 else '-'))
                else: out.append(x)
            else: out.append(x)
        open(folder + '/data/' + os.path.basename(f), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    # SECOND PASS: the printed sides become what the made-up observer would have reckoned: the lengths in the network of
    # his chosen route (Q) from his own noisy angles and base (not the truth), rounded to the half toise
    if sp['sa'] or sp.get('bias'):
        blocks, _ = SC.read(folder + '/data'); obs = net.observed(blocks); base = net.printed_base(blocks)
        obsQ = [o for o in obs if not any(set(d) == {o['v'], o['a'], o['b']} for d in ('FGH', 'GHI', 'HIK'))]
        PQ, vq, _, _ = net.solve(obsQ, net.start_from(R), base)
        for f in sorted(glob.glob(folder + '/data/p*.txt')):
            L = [x.rstrip('\n') for x in open(f, encoding='utf-8')]; out = []
            for x in L:
                p = [y.strip() for y in x.split('|')]
                if p[0] == 'SIDE':
                    T2 = SC.letters(p[2].split(' ou ')[0])
                    if len(T2) == 2 and all(t in PQ for t in T2) and set(T2) != {'A', 'B'}:
                        t = float(np.hypot(*(PQ[T2[0]] - PQ[T2[1]])))
                        if sp.get('northsides') and all(k in NORTHSET for k in T2): t *= 1 + sp['northsides']
                        half = round(t * 2) / 2; x = 'SIDE | %s | %s | %d | %s | %s' % (p[1], p[2], int(half), '3' if half % 1 else '-', p[5] if len(p) > 5 else '-')
                out.append(x)
            open(f, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    # today's survey of this world
    rows = ['# made-up world %s seed %d' % (name, seed)]
    for k, (cls, flag) in CLASS.items():
        la, lo = TR[k]; sig = 0.0 if not sp['tn'] else (0.05 if cls == 'G' else 2.0)
        de, dn = rng.normal(0, sig), rng.normal(0, sig)
        if sp['tn'] and k == 'S': a = rng.uniform(0, 2 * math.pi); de += 6 * math.cos(a); dn += 6 * math.sin(a)
        if sp.get('moved') and sp['moved'][0] == k: de += sp['moved'][1]; dn += sp['moved'][2]
        for mk, me, mn in sp.get('moved2', ()):
            if mk == k: de += me; dn += mn
        rows.append('%s\t%s\t%.8f\t%.8f\t%s\tmade up' % (k, cls, la + dn / 111200, lo + de / (111200 * math.cos(math.radians(la))), flag))
    open(folder + '/today.tsv', 'w', encoding='utf-8').write('\n'.join(rows) + '\n')
    par = ['# made-up world']
    for a, b in (('S', 'V'), ('Z', 'V')):
        par.append('%s\t%s\t%.2f\tmade up' % (a, b, abs(geo.meridian(TR[b][0]) - geo.meridian(TR[a][0])) / sp['tau'] * (1 + sp['eb'])))
    open(folder + '/parallels.tsv', 'w', encoding='utf-8').write('\n'.join(par) + '\n')
    a1 = geo.vincenty(TR['N'][0], TR['N'][1], TR['V'][0], TR['V'][1])[1]; west = (360 - a1) if a1 > 180 else -a1
    truth = dict(name=name, seed=seed, scale=sp['tau'] / (1 + sp['eb']), nv_west=west + sp.get('turn_min', 0.0) / 60, spec={k: (v if not isinstance(v, dict) else str(v)) for k, v in sp.items()})
    json.dump(truth, open(folder + '/truth.json', 'w'), indent=1)
    return truth


def run(name, seed=1, quiet=False):
    import picard, io, contextlib
    folder = H + 'scratch/world-%s-%d' % (name, seed); tr = make(name, seed, folder)
    if quiet:
        with contextlib.redirect_stdout(io.StringIO()):
            R = picard.reckon(folder + '/data', folder + '/today.tsv', folder + '/parallels.tsv', H + 'data/rough-places.tsv', None, his_nv=tr['nv_west'])
    else:
        R = picard.reckon(folder + '/data', folder + '/today.tsv', folder + '/parallels.tsv', H + 'data/rough-places.tsv', folder, his_nv=tr['nv_west'])
        print('\nTRUTH OF THIS WORLD (%s, seed %d): scale %.5f m to the printed toise; %s' % (name, seed, tr['scale'], tr['spec']))
    return R, tr


def many(name, n):
    import picard
    rows = []; tally = {}
    for seed in range(1, n + 1):
        R, tr = run(name, seed, quiet=True); l2 = R['l2']; V = picard.verdicts(R, quiet=True)
        for k, (v, why) in V.items(): tally.setdefault(k, {}).setdefault(v, 0); tally[k][v] += 1
        rq = l2['Q']['north_unflagged'] / l2['Q']['south_unflagged'] - 1; rh = l2['H']['north_unflagged'] / l2['H']['south_unflagged'] - 1
        rqa = l2['Q']['north'] / l2['Q']['south'] - 1; rha = l2['H']['north'] / l2['H']['south'] - 1
        rows.append((seed, R['l1'].get('middle', float('nan')) / tr['scale'] - 1, l2['ALL']['scale'] / tr['scale'] - 1, l2['Q']['scale'] / tr['scale'] - 1, rq, rh, rqa, rha,
                     l2['Q']['left_max'], l2['H']['left_max'], R['l3'][-1]['scale'] / tr['scale'] - 1, R['north']['diff_min'],
                     (R['l1']['north'] / R['l1']['south'] - 1) if R['l1'].get('north') and R['l1'].get('south') else float('nan'), round(R['l1']['within'] * len(R['l1']['sides']))))
    print('world %s, %d seeds (rQ, rH: north/south - 1 of each network WITHOUT the flagged landmarks; rQa, rHa: with all eight)' % (name, n))
    print('seed  L1mid-1   L2all-1   L2Q-1     rQ        rH        rQa       rHa       maxQ  maxH  L3-1      north\'  L1n/s-1   within')
    for r in rows: print('%3d  %+.1e  %+.1e  %+.1e  %+.1e  %+.1e  %+.1e  %+.1e  %5.1f %5.1f  %+.1e  %+5.1f  %+.1e  %d' % r)
    a = np.array([r[1:13] for r in rows], float)
    print('mean ' + '  '.join('%+.1e' % x for x in np.nanmean(a, axis=0)))
    print('sd   ' + '  '.join('%.1e ' % x for x in np.nanstd(a, axis=0)))
    print('largest size ' + '  '.join('%.1e' % x for x in np.nanmax(np.abs(a), axis=0)))
    def dec(i, j):
        q = sum(1 for r in rows if abs(r[j]) - abs(r[i]) > 2e-4); h = sum(1 for r in rows if abs(r[i]) - abs(r[j]) > 2e-4)
        return q, h, len(rows) - q - h
    print('the two routes, WITHOUT the flagged landmarks: nearer one Q %d, H %d; differing by more than 2 in 10,000: Q %d, H %d, silent %d' % ((sum(1 for r in rows if abs(r[4]) < abs(r[5])), sum(1 for r in rows if abs(r[4]) >= abs(r[5]))) + dec(4, 5)))
    print('the two routes, with all eight:               nearer one Q %d, H %d; differing by more than 2 in 10,000: Q %d, H %d, silent %d' % ((sum(1 for r in rows if abs(r[6]) < abs(r[7])), sum(1 for r in rows if abs(r[6]) >= abs(r[7]))) + dec(6, 7)))
    print('the lines by the program\'s own verdicts: ' + '; '.join('%s %s' % (k, ' '.join('%s %d' % kv for kv in sorted(v.items()))) for k, v in tally.items()))


if __name__ == '__main__':
    if sys.argv[1] == 'many': many(sys.argv[2], int(sys.argv[3]))
    else: run(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 1)

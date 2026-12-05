"""measure.py GSHHS_FILE LABELS.npz OUT.json [--processes N] -- the length of every country's coast at each opening of the dividers.

Countries.  A map unit of Natural Earth belongs to the country that Natural Earth gives it to (ADM0_A3), with these exceptions, fixed
before anything was measured (ENTITY below): Norway is its mainland unit only (Svalbard, Jan Mayen and Bouvet Island stand apart, as in
the Factbook); France is metropolitan France only (its overseas departments stand apart, as in the WRI's table and the Factbook's second
figure); the Netherlands are the European unit; China is without the Paracel Islands; New Zealand without Tokelau; Finland has Aland;
Cuba has Guantanamo; Cyprus is the whole island but for the two British bases; Somalia has Somaliland; the two Koreas have their halves
of the demilitarised zone; and shore that Natural Earth gives to Russia inside a box round Crimea (32.4 to 36.65 E, 44.3 to 46.3 N) is
counted with Ukraine, as both lists do.

Pieces.  A land polygon whose vertices all fall to one country is that country's, whole, and is walked as a closed shore from four
starting points.  A polygon shared by several countries is cut into arcs where the country changes; a stretch of less than 5 km of
shore that falls to another country than both its neighbours (a river mouth, a slip of the two maps against each other) goes to the
longer neighbour first.  An arc is walked from each end.  Shore with no map unit within 50 km belongs to nobody and is reported.

Openings: 0.5 km times the square root of 2, twenty times over (0.5 to 512 km)."""
import json, math, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dividers as D, gshhg
RULERS = [0.5 * 2 ** (k / 2.0) for k in range(21)]
ENTITY = {'NOW': 'NOR', 'NJM': 'NJM', 'NSV': 'NSV', 'BVT': 'BVT', 'FXX': 'FRA', 'GUF': 'GUF', 'MTQ': 'MTQ', 'GLP': 'GLP', 'REU': 'REU', 'MYT': 'MYT', 'NLX': 'NLD', 'NLY': 'NLY', 'PFA': 'PFA', 'TKL': 'TKL',
          'ALD': 'FIN', 'USG': 'CUB', 'CYN': 'CYP', 'CNM': 'CYP', 'SOL': 'SOM', 'KNX': 'KOR', 'KNZ': 'PRK'}
CRIMEA = (32.4, 36.65, 44.3, 46.3)
MIN_KM = 5.0
def entities(units, adm):
    """For each map unit (in the labels' order) the code of the country it is counted with."""
    return [ENTITY.get(u, a) for u, a in zip(units, adm)]
def smooth(lab, seg):
    """lab: a country for each vertex of a ring; seg[i]: km from vertex i to the next (the last to the first).  Runs of less than MIN_KM,
    shortest first, go to the longer of their two neighbours (and join it, and any run of the same country beyond).  Returns the new labels.
    Done on the list of runs with a heap, so that a continent with thousands of runs is not gone through once for each."""
    import heapq
    n = len(lab); st = np.nonzero(lab != np.roll(lab, 1))[0]
    if len(st) < 2: return lab
    cs = np.concatenate([[0.0], np.cumsum(seg)]); tot = float(cs[-1]); en = np.roll(st, -1)
    km = np.where(en > st, cs[en] - cs[st], tot - cs[st] + cs[en]).tolist(); rl = lab[st].tolist(); m = len(st)          # each run: its km, its country
    nxt = [(k + 1) % m for k in range(m)]; prv = [(k - 1) % m for k in range(m)]; alive = [True] * m; ver = [0] * m; left = m
    start = st.tolist(); heap = [(km[k], k, 0) for k in range(m)]; heapq.heapify(heap)
    def join(a, b):                   # run b (next after a) is taken into a
        nonlocal left
        km[a] += km[b]; alive[b] = False; nxt[a] = nxt[b]; prv[nxt[b]] = a; left -= 1; ver[a] += 1; heapq.heappush(heap, (km[a], a, ver[a]))
    while heap and left > 1:
        d, k, v = heapq.heappop(heap)
        if not alive[k] or v != ver[k]: continue
        if d >= MIN_KM: break
        a = prv[k]; b = nxt[k]; rl[k] = rl[a] if (a == b or km[a] >= km[b]) else rl[b]
        if left > 1 and rl[prv[k]] == rl[k] and prv[k] != k:
            a = prv[k]; join(a, k); k = a
        if left > 1 and rl[nxt[k]] == rl[k] and nxt[k] != k: join(k, nxt[k])
    out = lab.copy(); k0 = next(k for k in range(m) if alive[k]); k = k0
    while True:
        a = start[k]; b = start[nxt[k]]
        if left == 1: out[:] = rl[k]; break
        if b > a: out[a:b] = rl[k]
        else: out[a:] = rl[k]; out[:b] = rl[k]
        k = nxt[k]
        if k == k0: break
    return out
def pieces(polys, unit, ent_of_unit, codes):
    """Cut the polygons into each country's pieces.  Returns {code: [(closed, P, area_or_None), ...]}, and the km of shore that is nobody's."""
    out = {}; nobody = 0.0; off = 0; ix = {c: i for i, c in enumerate(codes)}; e_of_u = np.array([ix[c] for c in ent_of_unit] + [-1], dtype=np.int32)
    for p in polys:
        n = p['n']; u = unit[off:off + n]; off += n; lab = e_of_u[u]          # (a unit of -1 takes the last entry: nobody)
        if 'RUS' in ix:
            box = (lab == ix['RUS']) & (p['lon'] >= CRIMEA[0]) & (p['lon'] <= CRIMEA[1]) & (p['lat'] >= CRIMEA[2]) & (p['lat'] <= CRIMEA[3])
            if box.any(): lab = lab.copy(); lab[box] = ix['UKR']
        P = D.xyz(p['lon'], p['lat'])
        if len(P) > 1 and np.allclose(P[0], P[-1]): P = P[:-1]; lab = lab[:-1]          # (the dataset repeats a ring's first point at its end)
        if len(P) < 3: continue
        if (lab == lab[0]).all():
            if lab[0] < 0: nobody += D.raw_length(np.concatenate([P, P[:1]]))
            else: out.setdefault(codes[lab[0]], []).append((True, P, p['area']))
            continue
        seg = np.sqrt(((np.roll(P, -1, axis=0) - P) ** 2).sum(axis=1)); lab = smooth(lab, seg)
        if (lab == lab[0]).all():
            if lab[0] < 0: nobody += float(seg.sum())
            else: out.setdefault(codes[lab[0]], []).append((True, P, p['area']))
            continue
        st = np.nonzero(lab != np.roll(lab, 1))[0]
        for k in range(len(st)):
            a = st[k]; b = st[(k + 1) % len(st)]; Q = P[a:b] if b > a else np.concatenate([P[a:], P[:b]])
            if lab[a] < 0: nobody += D.raw_length(Q)
            else: out.setdefault(codes[lab[a]], []).append((False, Q, None))
    return out, nobody
def raw_of(pc): return sum(D.raw_length(np.concatenate([P, P[:1]])) if closed else D.raw_length(P) for closed, P, a in pc)
def length_of(pc, r):
    tot = 0.0
    for closed, P, a in pc:
        if closed:
            c = P.mean(axis=0); q = P - c
            if 2.0 * math.sqrt(float((q * q).sum(axis=1).max())) < r: continue          # nothing of it is r away from anything of it
            tot += D.length(P, r, True, 4)
        else: tot += D.length(P, r, False)
    return tot
_PC = None
def _task(a):
    code, k = a; return code, k, length_of(_PC[code], RULERS[k])
if __name__ == '__main__':
    import multiprocessing as mp
    t0 = time.time(); src, labf, outf = sys.argv[1:4]; nproc = int(sys.argv[sys.argv.index('--processes') + 1]) if '--processes' in sys.argv else 8
    L = np.load(labf); units = [str(x) for x in L['units']]; adm = [str(x) for x in L['adm']]; ent = entities(units, adm); codes = sorted(set(ent))
    polys = gshhg.read(src, levels=(1,)); assert [p['n'] for p in polys] == L['n'].tolist(), 'the labels are not of this file'
    _PC, nobody = pieces(polys, L['unit'], ent, codes); del polys
    res = {c: dict(raw=raw_of(pc), whole=sum(1 for x in pc if x[0]), arcs=sum(1 for x in pc if not x[0]), vertices=int(sum(len(x[1]) for x in pc)), area_whole=float(sum(x[2] for x in pc if x[0])),
                   largest_raw=max(D.raw_length(np.concatenate([x[1], x[1][:1]])) if x[0] else D.raw_length(x[1]) for x in pc), L=[None] * len(RULERS)) for c, pc in _PC.items()}
    tasks = sorted(((c, k) for c in _PC for k in range(len(RULERS))), key=lambda a: -res[a[0]]['vertices'] / RULERS[a[1]] - res[a[0]]['whole'])
    with mp.Pool(nproc) as pool:
        for code, k, v in pool.imap_unordered(_task, tasks, chunksize=4): res[code]['L'][k] = v
    json.dump(dict(rulers=RULERS, nobody_raw=nobody, countries=res), open(outf, 'w', encoding='utf-8'), indent=0, sort_keys=True)
    print('MEASURED: %d countries and territories, %d openings from %.1f to %.0f km; shore that is nobody\'s: %.0f km of the shoreline\'s own length; %.0f s' % (len(res), len(RULERS), RULERS[0], RULERS[-1], nobody, time.time() - t0))

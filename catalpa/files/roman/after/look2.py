# After the scoring, second look: the figures of the fresh reader's report on the draft page (and two of the checker's eighteenth report) counted again by me, and the
# check the reader asked for on the foot (a ball against the ellipsoid).  Not sealed; no expectation written (I had read both reports).
import sys, os, csv, math, collections, subprocess
import numpy as np
RM = os.path.expanduser('~/roman/'); D = os.path.expanduser('~/orient/'); sys.path.insert(0, RM + 'sheet'); sys.path.insert(0, RM + 'src'); sys.path.insert(0, D + 'src'); import score_roman as S, ostat, module as M, segs as SG
F = S.fields('italy'); G = S.groups(F); B = S.beside(F); X = S.extended(F)
rows = []; seen = set()
for r in csv.DictReader(open(D + 'out/axes/italy.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
    if r['id'] in seen or not ostat.use(r): continue
    seen.add(r['id']); rows.append((float(r['lat']), float(r['lon']), float(r['az_w']), (r['start_date'] or '').strip()))
lat = np.array([r[0] for r in rows]); lon = np.array([r[1] for r in rows]); az = np.array([r[2] for r in rows]); sd = [r[3] for r in rows]; key = [S.corner_key(a, b) for a, b in zip(lat, lon)]
rom = np.array([k in F and F[k]['flag'] is not None and abs(F[k]['tn']) >= S.OFF for k in key]); idx = np.flatnonzero(rom); tn = np.array([F[key[i]]['tn'] for i in idx]); dg, dc = S.dg_dc(az[idx], tn); kk = [key[i] for i in idx]; gg = np.array([G[k] for k in kk])
gtn = {g: float(np.mean([F[q]['tn'] for q in G if G[q] == g])) for g in set(G.values())}; rng = np.random.default_rng(31)
def boot(v, n=2000): return np.percentile([v[rng.integers(0, len(v), len(v))].mean() for _ in range(n)], [2.5, 97.5])
print(f'a. dates: of the {len(idx)} outlines, those with anything written as a date of building: ' + '; '.join(f'"{sd[i]}" ({dg[j]:.1f} from the grid, {dc[j]:.1f} from the compass)' for j, i in enumerate(idx) if sd[i]))
print(f'f. the middle church stands {np.median(dg):.1f} degrees from the grid and {np.median(dc):.1f} from the compass; {int((dg < dc).sum())} of {len(dg)} stand nearer the grid; within 10 degrees of the grid {int((dg <= 10).sum())}')
# b. the square 44 north 11 east
insq = np.array([k[0] // 10 == 44 and k[1] // 10 == 11 for k in key]); rsq = insq & np.array([k in F and F[k]['flag'] is not None for k in key]); bsq = insq & ~rsq & np.array([k in B for k in key]); osq = insq & ~rsq & ~bsq
d288 = lambda m: np.abs(S.fold45(az[m] - 28.8)); lad = np.arange(0, 45, 0.25); a_ = az[insq & ~rsq]; Mx = np.abs(S.fold45(a_[None, :] - lad[:, None])); bs = [lad[Mx[:, rng.integers(0, len(a_), len(a_))].mean(1).argmin()] for _ in range(500)]
print(f'b. the square at 44 north, 11 east: {int(insq.sum())} usable outlines in {len(set(k for k, t in zip(key, insq) if t))} fields; in its {len(set(k for k, t in zip(key, rsq) if t))} Roman fields {int(rsq.sum())}; the other {int((insq & ~rsq).sum())} stand {d288(insq & ~rsq).mean():.1f} degrees from a line at 28.8 and {np.abs(S.fold45(az[insq & ~rsq])).mean():.1f} from the compass, and lie nearest a bearing of {lad[Mx.mean(1).argmin()]:.2f} ({np.percentile(bs, 2.5):.2f} to {np.percentile(bs, 97.5):.2f}); the {int(osq.sum())} in fields neither Roman nor touching one: {d288(osq).mean():.1f} and {np.abs(S.fold45(az[osq])).mean():.1f}, {(d288(osq) <= 5).mean():.3f} within 5 degrees of the line')
# c. how large the control is
CONTROL = ['poland', 'denmark', 'czech-republic', 'sweden', 'norway', 'finland', 'ireland-and-northern-ireland']; tot = 0; runs = {}
for c in CONTROL + ['italy']:
    n35 = 0; nr = 0
    for r in csv.DictReader(open(RM + f'out/fields/{c}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if float(r['R']) >= S.RFLAG:
            n35 += 1; nr += sum(1 for a in 'en' if float(r[a + 'A']) >= S.AMIN and float(r[a + 'km']) >= S.KMMIN)
    runs[c] = (n35, nr); tot += n35 if c != 'italy' else 0
print(f'c. fields with a cross of {S.RFLAG} or more (the only ones the rule can find): the seven countries {tot}, Italy {runs["italy"][0]}; runs that keep the rule\'s conditions: ' + ', '.join(f'{c} {runs[c][1]}' for c in CONTROL + ['italy']))
# d. other gridded fields as strict as the Roman ones
tr = np.array([F[key[i]]['tn_rho'] for i in idx]); m3 = np.abs(tr) >= S.OFF; g3, c3 = S.dg_dc(az[idx][m3], tr[m3])
print(f'd. by the cross of the whole field\'s roads: Roman fields {int(m3.sum())} outlines, {g3.mean():.2f} from the cross, {c3.mean():.2f} from the compass, {(g3 <= 5).mean():.3f} within 5 degrees of the cross; mean strength of the cross over their fields {np.mean([F[k]["R"] for k in set(kk)]):.2f}')
for rmin in (0.4, 0.55):
    oth = np.array([k in F and F[k]['flag'] is None and k not in B and F[k]['R'] >= rmin and abs(F[k]['tn_rho']) >= S.OFF for k in key]); io = np.flatnonzero(oth); go, co = S.dg_dc(az[io], np.array([F[key[i]]['tn_rho'] for i in io])); fs = set(key[i] for i in io)
    print(f'   other fields with a cross of {rmin} or more, turned {S.OFF:.0f} degrees or more, not beside a Roman field: {len(io)} outlines in {len(fs)} fields; {go.mean():.2f} from the cross, {co.mean():.2f} from the compass, {(go <= 5).mean():.3f} within 5 degrees of the cross; mean strength {np.mean([F[k]["R"] for k in fs]):.2f}')
# e. each church given another grid's bearing
gs = sorted(set(gg)); ds = []
for _ in range(2000):
    perm = gs[:]
    while any(p == g for p, g in zip(perm, gs)): perm = [gs[i] for i in rng.permutation(len(gs))]
    mp = dict(zip(gs, perm)); ds.append(float(np.abs(S.fold45(az[idx] - np.array([gtn[mp[g]] for g in gg]))).mean()))
print(f'e. each grid\'s churches measured from another grid\'s bearing (the grids dealt again so that none keeps its own, 2,000 times): mean distance {np.mean(ds):.1f} ({np.percentile(ds, 2.5):.1f} to {np.percentile(ds, 97.5):.1f}), against {dg.mean():.1f} from their own')
# g, h. grid by grid: the margin against the compass and its range (the grid's churches drawn again); within 5 degrees of each
Q = S.squares()
for g in gs:
    m = gg == g; d = dg[m] - dc[m]; lo, hi = boot(d); print(f'h. grid {g} ({int(m.sum())} outlines; {sum(1 for q in G if G[q] == g)} field(s), found by {"/".join(sorted(set(F[q]["flag"] for q in G if G[q] == g)))}): grid less compass {d.mean():+.1f} ({lo:+.1f} to {hi:+.1f}); within 5 degrees of the grid {int((dg[m] <= 5).sum())}, of the compass {int((dc[m] <= 5).sum())}; nearer the grid {int((dg[m] < dc[m]).sum())}')
far = [4, 5, 6, 7]; dsq = np.full(len(idx), np.nan)
for g in far:
    m = gg == g; c = collections.Counter((k[0] // 10, k[1] // 10) for k, t in zip(kk, m) if t); dsq[m] = np.abs(S.fold45(az[idx][m] + Q[c.most_common(1)[0][0]]))
m4 = np.isin(gg, far); m3_ = np.isin(gg, [4, 5, 6]); print(f'g. the four grids of R7: {int(m4.sum())} outlines, {dg[m4].mean():.2f} from the grid, {dc[m4].mean():.2f} from the compass, {np.nanmean(dsq[m4]):.2f} from their square\'s direction; without Padua\'s: {int(m3_.sum())} outlines, {dg[m3_].mean():.2f}, {dc[m3_].mean():.2f}, {np.nanmean(dsq[m3_]):.2f}')
single = np.array([sum(1 for q in G if G[q] == g) == 1 for g in gg]); print(f'   the three grids of a single field: {int(single.sum())} outlines, {dg[single].mean():.2f} from the grid, {dc[single].mean():.2f} from the compass; the four of two fields or more: {int((~single).sum())} outlines, {dg[~single].mean():.2f} and {dc[~single].mean():.2f}')
# j. the rule with its band moved to every other step of 20 m
allr = [r for r in csv.DictReader(open(RM + 'out/fields/italy.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)]
def nflag(lo, hi):
    nb = no = 0
    for r in allr:
        if float(r['R']) < S.RFLAG: continue
        e = lo <= float(r['eS']) <= hi; n = lo <= float(r['nS']) <= hi
        if e and n: nb += 1
        elif (e and float(r['eA']) >= S.AMIN and float(r['ekm']) >= S.KMMIN) or (n and float(r['nA']) >= S.AMIN and float(r['nkm']) >= S.KMMIN): no += 1
    return nb, no
res = [(lo, nflag(lo, lo + 20.0)) for lo in np.arange(400.0, 1200.0, 20.0)]
print('j. Italian fields flagged with the band moved (lower end of a band of 20 m: by both arms + by one): ' + ' '.join(f'{int(lo)}:{b}+{o}' for lo, (b, o) in res))
oth_ = [b + o for lo, (b, o) in res if lo not in (700.0, 1180.0)]; print(f'   the 38 bands other than 700-720 and the one at the search\'s upper limit: {min(oth_)} to {max(oth_)} fields, mean {np.mean(oth_):.1f}; 700-720: {sum(nflag(700.0, 720.0))}; 1180-1200 (the limit): {sum(nflag(1180.0, 1200.0))}')
# i. the foot: a ball of 6,371 km against the ellipsoid, for the grids of two fields or more
import foot as FT
print('i. each grid\'s spacing along the arm nearest north | nearest east, with metres to a degree from the WGS84 ellipsoid (as everywhere on this sheet) and from a ball of 6,371 km:')
for g in sorted(set(G.values())):
    ks = sorted(q for q in G if G[q] == g)
    if len(ks) < 2: continue
    la = [q[0] / 10.0 for q in ks]; lo = [q[1] / 10.0 for q in ks]; box = f'{min(lo):.1f},{min(la):.1f},{max(lo) + 0.1:.1f},{max(la) + 0.1:.1f}'; pbf = RM + f'work/l2grid{g}.osm.pbf'; gj = RM + f'work/l2grid{g}.geojsonseq'
    subprocess.run(['osmium', 'extract', '-b', box, FT.PBF, '-o', pbf, '--overwrite'], check=True, capture_output=True); subprocess.run(['osmium', 'export', pbf, '-f', 'geojsonseq', '-o', gj, '--overwrite'], check=True, capture_output=True)
    la_, lo_, b, L = SG.read(gj); os.remove(gj); os.remove(pbf); fk = M.field_key(la_, lo_); m = np.isin(fk, [q[0] * 100000 + q[1] for q in ks]); la_, lo_, b, L = la_[m], lo_[m], b[m].astype(float), L[m].astype(float); la0, lo0 = (min(la) + max(la) + 0.1) / 2, (min(lo) + max(lo) + 0.1) / 2
    x, y = M.xy(la_, lo_, la0, lo0); n1 = FT.best(x, y, b, L, gtn[g] % 180.0); e1 = FT.best(x, y, b, L, (gtn[g] + 90.0) % 180.0)
    mb = math.radians(1.0) * 6371000.0; xb = (lo_ - lo0) * mb * math.cos(math.radians(la0)); yb = (la_ - la0) * mb; n2 = FT.best(xb, yb, b, L, gtn[g] % 180.0); e2 = FT.best(xb, yb, b, L, (gtn[g] + 90.0) % 180.0)
    print(f'   grid {g}: ellipsoid {n1[1]:.1f} | {e1[1]:.1f} (east less north {e1[1] - n1[1]:+.1f}); ball {n2[1]:.1f} | {e2[1]:.1f} (east less north {e2[1] - n2[1]:+.1f})')

# After-looks at the north-south churches' slope (expectations B1, B2 in expect-after.md, written before this was run).   look1.py > look1.out
import sys, os, csv, math, collections
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'grid'); sys.path.insert(0, D + 'dates')
import ostat, score_orient as so, score_grid as sg
from year import year
OP = ostat.offset_plain_h; rows = []; seen = set()
for cn in so.COUNTRIES:
    G = {r['id']: r for r in csv.DictReader(open(D + f'out/ground/{cn}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
    for r in csv.DictReader(open(D + f'out/axes/{cn}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if r['id'] in seen or not ostat.use(r): continue
        seen.add(r['id']); g = G[r['id']]; y = year(r['start_date']); rows.append((cn, float(r['lat']), float(r['lon']), float(r['az_w']), float(r['elong']), math.hypot(float(g['gx']), float(g['gy'])), y if y is not None else 9999))
ctry = np.array([r[0] for r in rows]); A = np.array([r[1:] for r in rows]); lat, lon, az, el, slp, yr = (A[:, i] for i in range(6)); bins = np.floor(az % 180.0).astype(int); nfam = (az < 30) | (az >= 150); t = -np.where(az < 30, az, az - 180.0)
sq = (np.floor(lat) * 1000 + np.floor(lon)).astype(np.int64); fld = (np.floor(lat * 10) * 100000 + np.floor(lon * 10)).astype(np.int64); blk = (np.floor(lat / 3) * 1000 + np.floor(lon / 3)).astype(np.int64)
def elsewhere(mask):
    """each north-south outline's o from the outlines marked by mask in its square, less those of its own field"""
    u, ki = np.unique(sq, return_inverse=True); uf, fi = np.unique(fld, return_inverse=True); H = np.zeros((len(u), 180)); Hf = np.zeros((len(uf), 180)); np.add.at(H, (ki[mask], bins[mask]), 1.0); np.add.at(Hf, (fi[mask], bins[mask]), 1.0); o = np.full(len(az), np.nan); pair = {}
    for i in np.where(nfam)[0]:
        pk = (ki[i], fi[i])
        if pk not in pair:
            h = H[ki[i]] - Hf[fi[i]]; v = OP(h) if h.sum() >= 150 else float('nan'); pair[pk] = v if not (math.isnan(v) or abs(v) > 30.0) else float('nan')
        o[i] = pair[pk]
    return o
o1 = elsewhere(np.ones(len(az), bool)); k1 = nfam & ~np.isnan(o1); kl = k1 & (el >= sg.LONG)
def one(name, k, o=o1):
    if k.sum() < 300: print(f'   {name}: too few ({int(k.sum())})'); return
    b, lo, hi, lo3, hi3, m, m3, n_ = sg.slope(o[k], t[k], sq[k], blk[k]); print(f'   {name}: slope {b:+.3f} (squares drawn again: {lo:+.3f} to {hi:+.3f}; blocks: {lo3:+.3f} to {hi3:+.3f}); {n_} outlines in {m} squares')
one('the sealed R2 again, as a check on this program (sealed: +0.213 on 15437)', kl); assert int(kl.sum()) == 15437
print('\nB1. BY THE SLOPE OF THE GROUND (the long north-south outlines)')
one('level sites (under 2 in 100)', kl & (slp < 0.02)); one('2 to 5 in 100', kl & (slp >= 0.02) & (slp < 0.05)); one('5 in 100 or more', kl & (slp >= 0.05))
oL = elsewhere(slp < 0.02); one('level sites, with the region\'s direction reckoned from level sites alone', nfam & ~np.isnan(oL) & (el >= sg.LONG) & (slp < 0.02), oL)
print('\nB2. INSIDE AND BETWEEN BLOCKS OF THREE DEGREES (the long north-south outlines)')
ub, bi = np.unique(blk[kl], return_inverse=True); nb = np.bincount(bi).astype(float); ob = np.bincount(bi, o1[kl]) / nb; tb = np.bincount(bi, t[kl]) / nb; oi = o1[kl] - ob[bi]; ti = t[kl] - tb[bi]
bin_ = float((oi * ti).sum() / (oi * oi).sum()); bbt = float(np.cov(ob, tb, aweights=nb, bias=True)[0, 1] / np.cov(ob, ob, aweights=nb, bias=True)[0, 1]); rng = np.random.default_rng(20261206); us, si = np.unique(sq[kl], return_inverse=True); S1 = np.bincount(si, oi * ti); S2 = np.bincount(si, oi * oi); ds = []
for _ in range(1000): ix = rng.integers(0, len(us), len(us)); ds.append(S1[ix].sum() / S2[ix].sum())
lo, hi = np.percentile(ds, [2.5, 97.5]); print(f'   inside blocks (each block\'s means taken off): slope {bin_:+.3f} ({lo:+.3f} to {hi:+.3f}, squares drawn again); between the {len(ub)} blocks\' means: {bbt:+.3f}; of the spread of o among these outlines, {(oi * oi).sum() / ((o1[kl] - o1[kl].mean()) ** 2).sum():.2f} lies inside blocks')
uc, ci = np.unique(ctry[kl], return_inverse=True); oc = o1[kl] - (np.bincount(ci, o1[kl]) / np.bincount(ci))[ci]; tc = t[kl] - (np.bincount(ci, t[kl]) / np.bincount(ci))[ci]; print(f'   inside countries (each country\'s means taken off): slope {(oc * tc).sum() / (oc * oc).sum():+.3f}')
print('\nBY DATE OF THE NORTH-SOUTH CHURCH (no expectation; all lengths, since dated ones are few)')
for name, a_, b_ in (('to 1499', 0, 1499), ('1500 to 1799', 1500, 1799), ('1800 to 1899', 1800, 1899), ('1900 on', 1900, 9000), ('no date', 9999, 9999)): one(name, k1 & (yr >= a_) & (yr <= b_))
print('\nBY SIZE OF PLACE (the count of usable outlines in the outline\'s own tenth-of-a-degree field; the long ones)'); cf = collections.Counter(fld.tolist()); nf_ = np.array([cf[v] for v in fld])
one('fields with 1 to 3 outlines (open country)', kl & (nf_ <= 3)); one('4 to 15', kl & (nf_ >= 4) & (nf_ <= 15)); one('16 or more (towns)', kl & (nf_ >= 16))

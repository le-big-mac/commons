#!/usr/bin/env python3
"""audit.py: do the old daily records of the German weather service keep their SCALE?  (After the old Leipzig temperatures turned out to have four fifths of
their later scale, as if Reaumur degrees had been filed as Celsius: ~/swithin3/after/looks3.py.)

 The stations: every entry of the service's list that begins by 1 January 1900 (68: the 31 that still run, in ~/swithin2/data/dwd/zips, and the 37 that have
   closed, in ~/swithin2/data/dwd/zips2).  Every day in the files, from 1759 to 2025.
 A DECADE is ten calendar years from 1761, 1771, ... (the last one 2011 to 2025; 1759 and 1760 go with 1761 to 1770).
 For a pair of stations and a decade with 1,500 or more days on which both have a value:
   WARMTH: the spread (standard deviation) of the one's daily mean temperatures over the other's on those days;
   RAIN:   the one's total rain over the other's on those days;   WET DAYS: the one's count of days with 1.0 mm or more over the other's.
 Each pair's ratio is divided by that pair's own middle ratio (the median over its decades; pairs with fewer than three decades are left out), so that what a
 station is like against another (sea, mountain, valley) drops out and only a CHANGE remains.  A station-decade's figure is the MEDIAN of those over all its
 partners (three or more partners wanted).  A figure of 0.80 says: in that decade the station had four fifths of its usual scale against everyone else.
 MARKED: warmth outside 0.92 to 1.08; rain outside 0.80 to 1.25; wet days outside 0.80 to 1.25.

usage: audit.py check     a made-up set of 12 stations with one scale fault, one gauge read as sums and one dry decade planted: are they found, and nothing else?
       audit.py seen      the 31 stations that still run, warmth only (already looked at in ~/swithin3/after/looks4.py): Leipzig must come back
       audit.py real      all 68 stations, warmth, rain and wet days (refuses unless the sheet's fingerprint is in place)"""
import os, sys, re, zipfile, hashlib, datetime as dt
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
H = os.path.expanduser; HH = H('~/scales/'); Z1 = H('~/swithin2/data/dwd/zips/'); Z2 = H('~/swithin2/data/dwd/zips2/'); LIST = H('~/swithin2/data/dwd/stations.txt')
D0 = dt.date(1759, 1, 1); ND = (dt.date(2025, 12, 31) - D0).days + 1; YR = np.array([(D0 + dt.timedelta(int(i))).year for i in range(ND)])
DEC = np.clip((YR - 1761) // 10, 0, 25); NDEC = 26; dec_name = lambda k: '%d' % (1761 + 10 * k)
MINDAYS, MINPART = 1500, 3; BAND = dict(warmth=(0.92, 1.08), rain=(0.80, 1.25), wet=(0.80, 1.25))
def names():
    out = {}
    for line in open(LIST, encoding='latin-1').read().split('\n')[2:]:
        m = re.match(r'^(\d{5}) (\d{8}) (\d{8})\s+(-?\d+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(.*)$', line)
        if m: out[m.group(1)] = re.split(r'\s{2,}', m.group(7).strip())[0].split('(')[0].strip()
    return out
def read_zip(path):
    z = zipfile.ZipFile(path); prod = [n for n in z.namelist() if n.startswith('produkt_klima_tag')]; assert len(prod) == 1; rain = np.full(ND, np.nan); tmk = np.full(ND, np.nan)
    with z.open(prod[0]) as f:
        head = [c.strip() for c in f.readline().decode('latin-1').split(';')]; cd, cr, ct = head.index('MESS_DATUM'), head.index('RSK'), head.index('TMK')
        for raw in f:
            p = raw.decode('latin-1').split(';')
            if len(p) <= max(cr, ct): continue
            ds = p[cd].strip(); y = int(ds[:4])
            if y < 1759 or y > 2025: continue
            i = (dt.date(y, int(ds[4:6]), int(ds[6:8])) - D0).days; r = float(p[cr]); t = float(p[ct])
            if r > -900: rain[i] = r
            if t > -900: tmk[i] = t
    return rain, tmk
def load(which):
    files = sorted([Z1 + f for f in os.listdir(Z1)] + ([Z2 + f for f in os.listdir(Z2)] if which == 'all' else [])); cache = HH + 'data/cache-%s.npz' % which
    ids = [os.path.basename(f).split('_')[2] for f in files]
    if os.path.exists(cache):
        c = np.load(cache)
        if list(c['ids']) == ids: return ids, c['rain'], c['tmk']
    R = np.empty((len(files), ND), np.float32); T = np.empty((len(files), ND), np.float32)
    for k, f in enumerate(files): R[k], T[k] = read_zip(f)
    np.savez_compressed(cache, ids=np.array(ids), rain=R, tmk=T); return ids, R, T
def decade_sums(V):
    """for each station and decade: the days with a value, the sum and the sum of squares, by decade; and for pairs the same on the days both have (done pair by pair below)"""
    return None
def audit(V, kind):
    """V: stations x days.  Returns the stations x decades table of figures (NaN where too few partners) and the number of partners"""
    ns = V.shape[0]; ok = ~np.isnan(V); ratio = np.full((ns, ns, NDEC), np.nan)
    onehot = [(DEC == k) for k in range(NDEC)]
    for a in range(ns):
        for b in range(a + 1, ns):
            both = ok[a] & ok[b]
            if both.sum() < 3 * MINDAYS: continue
            for k in range(NDEC):
                sel = both & onehot[k]
                if sel.sum() < MINDAYS: continue
                x, y = V[a][sel].astype(float), V[b][sel].astype(float)
                if kind == 'warmth': r = x.std() / y.std()
                elif kind == 'rain': r = x.sum() / y.sum() if y.sum() > 0 else np.nan
                else: r = (x >= 1.0 - 1e-9).sum() / max(1, (y >= 1.0 - 1e-9).sum())
                ratio[a, b, k] = r; ratio[b, a, k] = 1 / r if r > 0 else np.nan
    fig = np.full((ns, NDEC), np.nan); npart = np.zeros((ns, NDEC), int)
    with np.errstate(invalid='ignore', all='ignore'):
        cnt = (~np.isnan(ratio)).sum(2); med = np.where(cnt >= 3, np.nanmedian(np.where(np.isnan(ratio), np.nan, ratio), axis=2), np.nan); rel = ratio / med[:, :, None]
        for a in range(ns):
            for k in range(NDEC):
                v = rel[a, :, k]; v = v[~np.isnan(v)]; npart[a, k] = len(v)
                if len(v) >= MINPART: fig[a, k] = np.median(v)
    return fig, npart
def report(ids, nm, fig, npart, kind, P):
    lo, hi = BAND[kind]; n = int((~np.isnan(fig)).sum()); inside = int(np.nansum((fig >= lo) & (fig <= hi))); marks = [(ids[a], k, fig[a, k], npart[a, k]) for a in range(len(ids)) for k in range(NDEC) if not np.isnan(fig[a, k]) and not (lo <= fig[a, k] <= hi)]
    P('%s: %d station-decades with a figure; %d within %.2f to %.2f; %d MARKED%s' % (kind.upper(), n, inside, lo, hi, len(marks), ':' if marks else ''))
    for s, k, v, p_ in marks: P('   %s %-24s %s to %s: %.2f (against %d others)' % (s, nm.get(s, '?')[:24], dec_name(k), '2025' if k == NDEC - 1 else str(1770 + 10 * k), v, p_))
    return marks
def check():
    out = []; P = out.append; rng = np.random.default_rng(7); ns = 12; doy = np.array([(D0 + dt.timedelta(int(i))).timetuple().tm_yday for i in range(ND)])
    amp = rng.uniform(7.5, 10.5, ns); base = rng.uniform(5, 10, ns); common = np.zeros(ND); cur = 0.0; e = rng.standard_normal(ND) * 2.4
    for t in range(ND): cur = 0.8 * cur + e[t]; common[t] = cur
    T = base[:, None] - amp[:, None] * np.cos(2 * np.pi * (doy - 20) / 365.25)[None, :] + 0.9 * common[None, :] + rng.standard_normal((ns, ND)) * 1.2
    wetc = rng.random(ND) < 0.3; W = np.where(rng.random((ns, ND)) < 0.75, wetc[None, :], rng.random((ns, ND)) < 0.3); R = np.where(W, 1.0 + rng.exponential(4.0, (ns, ND)) * rng.uniform(0.8, 1.3, ns)[:, None], 0.0)
    for s in range(ns):
        a = rng.integers(1781, 1900); T[s, YR < a] = np.nan; R[s, YR < a + 20] = np.nan
    T[3, YR < 1864] *= 0.8                                                    # a scale fault: four fifths before 1864
    k = np.where((YR >= 1871) & (YR <= 1880))[0]                               # a gauge read every third day in one decade: the sums entered on the day of reading
    for i in k[::3]: R[5, i] = np.nansum(R[5, i:i + 3]); R[5, i + 1:i + 3] = 0.0
    R[8, (YR >= 1901) & (YR <= 1910)] *= 0.6                                    # a gauge that caught too little in one decade
    P('audit.py check: 12 made-up stations; planted: station 3 has four fifths of its scale of warmth before 1864; station 5 is read every third day from 1871 to 1880; station 8 catches 0.6 of its rain from 1901 to 1910')
    ids = ['%05d' % s for s in range(ns)]; nm = {i: 'made-up %d' % k for k, i in enumerate(ids)}; got = {}
    for kind, V in (('warmth', T), ('rain', R), ('wet', R)): fig, npart = audit(V, kind); got[kind] = report(ids, nm, fig, npart, kind, P)
    okw = all(m[0] == '00003' and 0.76 < m[2] < 0.86 for m in got['warmth']) and len(got['warmth']) >= 3
    okr = any(m[0] == '00008' and m[1] == 14 and 0.55 < m[2] < 0.66 for m in got['rain']) and all(m[0] == '00008' for m in got['rain'])
    okd = any(m[0] == '00005' and m[1] == 11 for m in got['wet']) and all(m[0] in ('00005', '00008') for m in got['wet'])
    P('CHECK ' + ('PASSED' if okw and okr and okd else 'FAILED') + ' (warmth: only station 3 marked, near 0.80, in three or more decades; rain: station 8 marked in 1901 to 1910 and no other station; wet days: station 5 marked in 1871 to 1880, and nothing but stations 5 and 8)'); return out
def run(which, kinds):
    out = []; P = out.append; ids, R, T = load(which); nm = names()
    P('audit.py %s: %d stations; days from 1759 to 2025; a decade from 1761, 1771, ...' % ('real' if which == 'all' else 'seen', len(ids)))
    for kind in kinds: fig, npart = audit(T if kind == 'warmth' else R, kind); report(ids, nm, fig, npart, kind, P); np.save(HH + 'out/fig-%s-%s.npy' % (which, kind), fig)
    return out
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'real': assert os.path.exists(HH + 'sheet/SHEET-SHA256') and hashlib.sha256(open(HH + 'sheet/sheet.md', 'rb').read()).hexdigest() == open(HH + 'sheet/SHEET-SHA256').read().split()[0], 'the sheet is not fingerprinted, or has changed'
    print('\n'.join(check() if mode == 'check' else run('31', ['warmth']) if mode == 'seen' else run('all', ['warmth', 'rain', 'wet'])))

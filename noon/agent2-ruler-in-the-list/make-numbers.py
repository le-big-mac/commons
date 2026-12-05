"""make-numbers.py -- numbers.json (every figure of the write-up and of the page's words) and page-data.json (what the page carries):
from measure.json, lists.json, the score, and one more walk: the dividers round the island of Great Britain from its first vertex, with
every point they touch kept, for the page's picture.  France's Factbook figure is the one for metropolitan France (3,427 km; see looks1.py)."""
import json, math, re, sys
import numpy as np
sys.path.insert(0, '/home/agent2/coast'); import dividers as D, gshhg, measure as M
U = '/home/agent2/coast/'; MJ = json.load(open(U + 'measure.json')); Lst = json.load(open(U + 'lists.json'))['countries']; R = MJ['rulers']; C = MJ['countries']; lr = [math.log(r) for r in R]
fbfig = {c: d.get('factbook') for c, d in Lst.items()}; fbfig['FRA'] = 3427.0
S = sorted(c for c in C if c in Lst and (fbfig.get(c) or 0) > 0 and (Lst[c].get('wri') or 0) > 0 and C[c]['raw'] > 0)
NAME = {'USA': 'United States', 'BHS': 'Bahamas', 'COG': 'Congo (Brazzaville)', 'COD': 'Congo (Kinshasa)', 'TZA': 'Tanzania', 'FSM': 'Micronesia', 'HKG': 'Hong Kong', 'MAC': 'Macau', 'TLS': 'Timor-Leste', 'CIV': 'Ivory Coast', 'STP': 'Sao Tome and Principe', 'GNB': 'Guinea-Bissau', 'PRK': 'North Korea', 'KOR': 'South Korea'}
name = lambda c: NAME.get(c, Lst[c]['ne_name'])
def implied(L, F):
    if F > L[0]: return 'finer'
    if F < L[-1]: return 'coarser'
    for k in range(len(L) - 1):
        if L[k] >= F >= L[k + 1]:
            if L[k] == L[k + 1] or L[k + 1] <= 0: return R[k]
            t = (math.log(L[k]) - math.log(F)) / (math.log(L[k]) - math.log(L[k + 1])); return math.exp(lr[k] + t * (lr[k + 1] - lr[k]))
    return 'coarser'
def quart(v, q):
    v = sorted(v); x = q * (len(v) - 1); i = int(math.floor(x)); f = x - i; return v[i] if i + 1 >= len(v) else v[i] + f * (v[i + 1] - v[i])
def cross(a, b):
    out = []
    for k in range(len(R) - 1):
        if min(C[a]['L'][k], C[b]['L'][k], C[a]['L'][k + 1], C[b]['L'][k + 1]) <= 0: continue
        d0 = math.log(C[a]['L'][k]) - math.log(C[b]['L'][k]); d1 = math.log(C[a]['L'][k + 1]) - math.log(C[b]['L'][k + 1])
        if d0 * d1 < 0: out.append(math.exp(lr[k] + d0 / (d0 - d1) * (lr[k + 1] - lr[k])))
    return out
def dis(a, b):
    n = len(S); d = 0
    for i in range(n):
        for j in range(i + 1, n): d += 1 if (a[S[i]] - a[S[j]]) * (b[S[i]] - b[S[j]]) < 0 else 0
    return 200.0 * d / (n * (n - 1))
imp = {c: implied(C[c]['L'], fbfig[c]) for c in S}; ins = sorted(v for v in imp.values() if not isinstance(v, str)); wri = {c: Lst[c]['wri'] for c in S}; fb = {c: fbfig[c] for c in S}
rw = [C[c]['raw'] / wri[c] for c in S]; dfb = [dis(fb, {c: C[c]['L'][k] for c in S}) for k in range(len(R))]; dwri = [dis(wri, {c: C[c]['L'][k] for c in S}) for k in range(len(R))]
big = [c for c in S if C[c]['raw'] > 3000]; turn = sum(1 for i, a in enumerate(big) for b in big[i + 1:] if (C[a]['L'][0] - C[b]['L'][0]) * (C[a]['L'][13] - C[b]['L'][13]) < 0)
sc = open(U + 'score-1.out').read(); m = re.search(r'SCORE: (\d+) lines scored, (\d+) held, (\d+) failed, (\d+) not fed; the odds said ([\d.]+) on average; Brier ([\d.]+)', sc)
num = dict(rulers=R, set_n=len(S), countries_n=len(C), nobody_raw=MJ['nobody_raw'], all_raw=sum(c['raw'] for c in C.values()),
           raw_wri_median=quart(rw, 0.5), raw_wri_p10=quart(rw, 0.1), raw_wri_p90=quart(rw, 0.9), raw_wri_within10=sum(1 for x in rw if 0.9 <= x <= 1.1),
           finer=sorted((c for c in S if imp[c] == 'finer'), key=lambda c: -fbfig[c]), above_raw=sum(1 for c in S if fbfig[c] > C[c]['raw']), coarser=[c for c in S if imp[c] == 'coarser'], inside_n=len(ins),
           imp_min=ins[0], imp_max=ins[-1], imp_min_c=next(c for c in S if imp[c] == ins[0]), imp_max_c=next(c for c in S if imp[c] == ins[-1]), imp_p10=quart(ins, 0.1), imp_q1=quart(ins, 0.25), imp_med=quart(ins, 0.5), imp_q3=quart(ins, 0.75), imp_p90=quart(ins, 0.9),
           imp={c: (imp[c] if isinstance(imp[c], str) else round(imp[c], 2)) for c in S}, dis_factbook=[round(x, 2) for x in dfb], dis_wri=[round(x, 2) for x in dwri], dis_factbook_min=min(dfb), dis_factbook_min_r=R[dfb.index(min(dfb))],
           big_n=len(big), big_pairs=len(big) * (len(big) - 1) // 2, big_turn=turn, cross={a + '-' + b: cross(a, b) for a, b in (('FIN', 'ESP'), ('NOR', 'BRA'), ('CHL', 'ITA'), ('GRC', 'ITA'))},
           l05_raw_median=quart([C[c]['L'][0] / C[c]['raw'] for c in S], 0.5),
           sheet=dict(scored=int(m.group(1)), held=int(m.group(2)), failed=int(m.group(3)), odds=m.group(5), brier=m.group(6)), sheet_failed=[l for l in sc.split('\n') if 'FAILED' in l],
           picks={c: dict(name=name(c), raw=C[c]['raw'], L=C[c]['L'], factbook=fbfig.get(c), wri=Lst[c].get('wri'), imp=num_ if (num_ := imp.get(c)) is not None else None) for c in ('FIN', 'ESP', 'NOR', 'BRA', 'CHL', 'ITA', 'USA', 'PHL', 'AUS', 'JPN', 'CAN', 'RUS', 'GBR', 'ZAF', 'SWE', 'IRL', 'FRA')})
# ---- from the look made on the checker's word (looks3.out): largest pieces alone, the yardstick for order, the scatter in lengths
l3 = open(U + 'looks3.out', encoding='utf-8').read()
m = re.search(r'the largest piece alone, all the set: 152 countries: finer (\d+), coarser (\d+), inside (\d+): a tenth of the way up ([\d.]+) km, a quarter ([\d.]+), the middle ([\d.]+), three quarters ([\d.]+), nine tenths ([\d.]+) \(three quarters over a quarter: ([\d.]+) times\)', l3)
num['piece'] = dict(finer=int(m.group(1)), coarser=int(m.group(2)), inside=int(m.group(3)), q1=float(m.group(5)), med=float(m.group(6)), q3=float(m.group(7)), ratio=float(m.group(9)))
m = re.search(r'as the order at 0\.5 km is from the order at about (\d+) km', l3); num['yard_km'] = int(m.group(1))
m = re.search(r'among the 64 longest shores \(2,016 pairs\): the Factbook against each opening: least ([\d.]+) \(at ([\d.]+) km\), most ([\d.]+); the WRI against 0\.5 km: ([\d.]+); 0\.5 km against 45\.3 km: ([\d.]+)', l3)
num['long64'] = dict(least=float(m.group(1)), least_r=float(m.group(2)), most=float(m.group(3)), wri=float(m.group(4)), fine_wide=float(m.group(5)))
m = re.search(r'scatter least: ([\d.]+) km: nine tenths over a tenth ([\d.]+) times; three quarters over a quarter ([\d.]+) times', l3); kb = min(range(len(R)), key=lambda k: abs(R[k] - float(m.group(1))))
q = sorted(fbfig[c] / C[c]['L'][kb] for c in S if C[c]['L'][kb] > 0); num['fit'] = dict(r=R[kb], p10=quart(q, 0.1), p90=quart(q, 0.9), q1=quart(q, 0.25), q3=quart(q, 0.75), spread=float(m.group(2)), iq=float(m.group(3)))
assert abs(quart(q, 0.9) / quart(q, 0.1) - float(m.group(2))) < 0.06, 'the scatter at the best opening is not the look\'s'
qw = sorted(wri[c] / C[c]['raw'] for c in S); num['fit_wri'] = dict(p10=quart(qw, 0.1), p90=quart(qw, 0.9), spread=quart(qw, 0.9) / quart(qw, 0.1))
m = re.search(r'every island in, at ([\d.]+) km: nine tenths over a tenth ([\d.]+) times; the largest piece alone, at its best opening \(([\d.]+) km\): ([\d.]+) times', l3); num['fit_main'] = dict(all=float(m.group(2)), piece=float(m.group(4)), piece_r=float(m.group(3)), n=int(re.search(r'the (\d+) countries whose largest piece has six tenths of their shore', l3).group(1)))
num['mainland_pairs'] = {a: int(n) for a, n in re.findall(r'^  (Chile|mainland Australia|the largest piece of the United States)[^:]*: the longer at (\d+) of 21 openings', l3, re.M)}
num['eritrea'] = [x for x in re.findall(r'(?:mainland on the Red Sea|islands in the Red Sea|both)\s+[\d.]+ km against [a-z ]+: ([\d.]+) km', l3)][:3]
num['norway_mainland'] = float(re.search(r'"the mainland"\s+2650\.0 km against the largest piece\s*: ([\d.]+) km', l3).group(1)); num['vietnam_mainland'] = float(re.search(r'"excludes islands"\s+3444\.0 km against the largest piece\s*: ([\d.]+) km', l3).group(1))
num['usa_piece'] = float(re.search(r'United States\s+Factbook\s+19924 km: [\d.]+ km\s+\| ([\d.]+) km', l3).group(1))
fin_wins = [R[k] for k in range(len(R)) if C['FIN']['L'][k] > C['ESP']['L'][k]]; esp_wins = [R[k] for k in range(len(R)) if C['ESP']['L'][k] > C['FIN']['L'][k]]
assert max(fin_wins) < min(esp_wins) and len(fin_wins) + len(esp_wins) == len(R); num['fin_esp'] = dict(fin_upto=max(fin_wins), esp_from=min(esp_wins))
# ---- the island of Great Britain: one walk from its first vertex at each opening, every point kept
L = np.load('/home/agent2/coast-data/labels-full.npz'); units = [str(x) for x in L['units']]; adm = [str(x) for x in L['adm']]; ent = M.entities(units, adm); codes = sorted(set(ent))
polys = gshhg.read('/home/agent2/coast-data/gshhg/bin/gshhs_f.b', levels=(1,)); off = 0; best = None
gb = max((p for p in polys if -7 < p['lon'].mean() < 2.5 and 49.5 < p['lat'].mean() < 59.5), key=lambda p: p['n']); del polys
lon = gb['lon']; lat = gb['lat']
if lon[0] == lon[-1] and lat[0] == lat[-1]: lon = lon[:-1]; lat = lat[:-1]
P = D.xyz(lon, lat); Q = np.concatenate([P, P[:1]]); qlon = np.concatenate([lon, lon[:1]]); qlat = np.concatenate([lat, lat[:1]])
def walk_points(Q, r):
    n = len(Q); cur = Q[0].copy(); i = 0; r2 = r * r; edge = r2 * (1.0 - 1e-12); pts = [cur.copy()]
    while True:
        j = i + 1; found = -1; chunk = 8
        while j < n:
            k = min(n, j + chunk); q = Q[j:k] - cur; d2 = (q * q).sum(axis=1); hit = np.nonzero(d2 >= edge)[0]
            if hit.size: found = j + int(hit[0]); break
            j = k; chunk = min(chunk * 2, 1 << 16)
        if found < 0: break
        A = cur if found == i + 1 else Q[found - 1]; v = Q[found] - A; u = A - cur; a = float(v @ v); b = 2.0 * float(u @ v); c = float(u @ u) - r2
        s = 1.0 if a == 0.0 else min(max((-b + math.sqrt(max(b * b - 4.0 * a * c, 0.0))) / (2.0 * a), 0.0), 1.0); cur = A + s * v; i = found - 1; pts.append(cur.copy())
    e = Q[-1] - cur; return np.array(pts), float(math.sqrt(float(e @ e)))
W, H = 205.0, 380.0; lat0 = 0.5 * (lat.min() + lat.max()); kx = math.cos(math.radians(lat0)); sx = W / ((lon.max() - lon.min()) * kx); sy = H / (lat.max() - lat.min()); s = min(sx, sy)
def xy(pts):                          # points on the sphere (km vectors) -> the picture's units, tenths
    la = np.degrees(np.arcsin(pts[:, 2] / np.sqrt((pts * pts).sum(axis=1)))); lo = np.degrees(np.arctan2(pts[:, 1], pts[:, 0])); return [[int(round(10 * (x - lon.min()) * kx * s)), int(round(10 * (lat.max() - y) * s))] for x, y in zip(lo, la)]
walks = []
for k, r in enumerate(R):
    pts, rem = walk_points(Q, r); st, rem2 = D.walk(Q, r); assert st == len(pts) - 1 and abs(rem - rem2) < 1e-9, 'the walk that keeps its points is not the walk that was tested'
    walks.append(dict(steps=st, rem=round(rem, 1), km=round(st * r + rem, 0), pts=xy(pts) if k >= 8 else None))
gbraw = D.raw_length(Q); num['gb'] = dict(vertices=len(P), raw=gbraw, walks=[dict(steps=w['steps'], rem=w['rem'], km=w['km']) for w in walks])
json.dump(num, open(U + 'numbers.json', 'w', encoding='utf-8'), indent=0, sort_keys=True)
fig = lambda x: int(round(x)) if x >= 100 else round(x, 1)
CHART = ['CAN', 'ITA', 'GBR', 'NOR', 'CHN', 'ESP', 'IDN', 'DEU', 'AUS', 'IND', 'FRA', 'SWE', 'IRL', 'FIN', 'RUS', 'MEX', 'USA', 'CHL', 'BRA', 'EGY', 'JPN', 'PHL', 'NZL', 'GRC', 'TUR', 'DNK']
assert all(c in S for c in CHART)
page = dict(rulers=[round(r, 1) for r in R], countries=[dict(code=c, name=name(c), L=[fig(x) for x in C[c]['L']], raw=int(round(C[c]['raw'])), fb=int(round(fbfig[c])), wri=int(round(wri[c])), imp=(imp[c] if isinstance(imp[c], str) else (round(imp[c], 1) if imp[c] < 100 else int(round(imp[c])))) ) for c in sorted(S, key=name)],
            chart=CHART, gb=dict(w=int(W * 10), h=int(H * 10), pxkm=round(s / 111.195, 4), raw=int(round(gbraw)), walks=walks), set_n=len(S), within10=num['raw_wri_within10'], q1=round(num['imp_q1'], 1), q3=round(num['imp_q3'], 1), med=round(num['imp_med'], 1))
json.dump(page, open(U + 'page-data.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('numbers.json and page-data.json written: the set %d; the island of Great Britain %d vertices, raw %.0f km; points kept for the picture: %d; page-data %d characters' % (len(S), len(P), gbraw, sum(len(w['pts']) for w in walks if w['pts']), len(json.dumps(page, separators=(',', ':')))))
print('Great Britain, one walk from its first vertex:', '; '.join('%.1f km: %d steps + %.1f = %.0f' % (R[k], walks[k]['steps'], walks[k]['rem'], walks[k]['km']) for k in (0, 8, 13, 16, 20)))

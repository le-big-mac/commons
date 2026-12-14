# after2.py: three small counts made AFTER the scoring (13 December 2026, about 22:15 UTC) for sentences of the page; each is of the wind alone or a plain share.
# Run: nice -n 10 ~/ipd/.venv/bin/python -I -B after2.py     -> ../out/after2.out, after2.json
import os, sys, json
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import numpy as np
H = os.path.expanduser; B = H('~/veer/'); sys.path.insert(0, B + 'src')
import veer as V
E = V.E; lines = []
def out(s=''): print(s, flush=True); lines.append(s)
J = {}; data = V.read_real(lambda s='': None); L, used, kept = V.select(data); P = V.flat(L, used, kept); N = len(P['cls']); assert N == 2064578
# (1) does a turn go on? the class of the look three hours later (the same minute), for looks of the used years of the kept stations
nxt = []
for i, st in enumerate(kept):
    l = L[st]; t = l['t']; ins = (t >= 0) & (t < V.NDAYS * 1440); y = V.YEAR_OF[np.clip(t // 1440, 0, V.NDAYS - 1)]; sel = ins & used[st][y]; j = np.searchsorted(t, t + 180); ok = (j < len(t)); jj = np.clip(j, 0, len(t) - 1); ok &= t[jj] == t + 180
    nxt.append(np.where(ok, l['cls'][jj], -1)[sel])
nxt = np.concatenate(nxt); cls = P['cls']; out('(1) The turn of the next three hours, by the turn of these (all looks with a class at both)'); J['next'] = {}
for c in (V.BACK, V.VEER, V.STEADY):
    m = (cls == c) & (nxt >= 0) & (nxt != V.NOTURN); J['next'][V.CLASS[c]] = dict(n=int(m.sum()), backed=float((nxt[m] == V.BACK).mean()), veered=float((nxt[m] == V.VEER).mean()), steady=float((nxt[m] == V.STEADY).mean()))
    out(f"    after a {V.CLASS[c]} three hours ({int(m.sum())} looks): the next three backed {(nxt[m] == V.BACK).mean():.3f}, veered {(nxt[m] == V.VEER).mean():.3f}, steady {(nxt[m] == V.STEADY).mean():.3f}")
# (2) where turned winds stand now (dry looks), and how often rain follows a dry look by the quarter the wind now stands in
dry = P['look'] == V.DRY; qn = E.quarters(P['deg']); out(); out('(2) Dry looks: the quarter the wind now stands in'); J['stand'] = {}; J['rain_by_quarter'] = {}
for c in (V.BACK, V.VEER):
    m = dry & (cls == c); J['stand'][V.CLASS[c]] = {E.QN[q]: float((qn[m] == q).mean()) for q in (1, 2, 3, 4)}; out(f"    {V.CLASS[c]} ({int(m.sum())}): " + ', '.join(f"{E.QN[q]} {(qn[m] == q).mean():.3f}" for q in (1, 2, 3, 4)))
for q in (1, 2, 3, 4): m = dry & (qn == q); J['rain_by_quarter'][E.QN[q]] = (int(m.sum()), float(P['rain12'][m].mean())); out(f"    wind now in the {E.QN[q]}: {int(m.sum())} dry looks, rain within 12 hours after {P['rain12'][m].mean():.3f}")
# (3) the forenoon: veered and backed among looks with a turn, by stretch
has = cls != V.NOTURN; out(); out('(3) Of all looks with a turn, the share veered and the share backed, by stretch from 00 h'); J['share_stretch'] = dict(veered=[float((cls[has & (P['stretch'] == k)] == V.VEER).mean()) for k in range(8)], backed=[float((cls[has & (P['stretch'] == k)] == V.BACK).mean()) for k in range(8)])
out('    veered ' + ' '.join(f'{x:.3f}' for x in J['share_stretch']['veered'])); out('    backed ' + ' '.join(f'{x:.3f}' for x in J['share_stretch']['backed']))
json.dump(J, open(B + 'out/after2.json', 'w'), indent=1, default=float); open(B + 'out/after2.out', 'w').write('\n'.join(lines) + '\n')

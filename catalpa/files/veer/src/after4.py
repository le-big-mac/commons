# after4.py: one table, made AFTER the checker's making-again of after3.out (check-self-57, S1) offered a plainer way to say what the four signs
# by quarter have in common: which way does each turn lead, towards the south or away? Dry looks; the quarter in which the wind stood three hours before.
# Run: nice -n 10 ~/ipd/.venv/bin/python -I -B after4.py     -> ../out/after4.out, after4.json
import os, sys, json
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import numpy as np
H = os.path.expanduser; B = H('~/veer/'); sys.path.insert(0, B + 'src')
import veer as V
E = V.E; lines = []
def out(s=''): print(s, flush=True); lines.append(s)
J = {}; data = V.read_real(lambda s='': None); L, used, kept = V.select(data); P = V.flat(L, used, kept); assert len(P['cls']) == 2064578
cls, look = P['cls'], P['look']; Bk, Vr = cls == V.BACK, cls == V.VEER; dry = look == V.DRY; qn = E.quarters(P['deg']); qt = E.quarters(P['deg_then']); tw = np.abs(P['deg'] - 180) < np.abs(P['deg_then'] - 180)
out('Dry looks that had backed or veered, by the quarter in which the wind stood three hours before: the share whose turn leads towards the south (the direction now nearer to 180 than the direction then), and the share that still stand in that quarter')
for q in (1, 2, 3, 4):
    b = dry & Bk & (qt == q); v = dry & Vr & (qt == q); J[E.QN[q]] = dict(back_tw=float(tw[b].mean()), veer_tw=float(tw[v].mean()), back_stay=float((qn[b] == q).mean()), veer_stay=float((qn[v] == q).mean()), nb=int(b.sum()), nv=int(v.sum()))
    out(f"    stood in the {E.QN[q]}: backed ({int(b.sum())}): towards the south {tw[b].mean():.3f}, still in the quarter {(qn[b] == q).mean():.3f}; veered ({int(v.sum())}): towards the south {tw[v].mean():.3f}, still in the quarter {(qn[v] == q).mean():.3f}")
m = dry & (Bk | Vr) & (qt > 0); J['stay_all'] = float((qn[m] == qt[m]).mean()); out(f"    of all of them, still in the quarter they stood in: {J['stay_all']:.3f}")
json.dump(J, open(B + 'out/after4.json', 'w'), indent=1, default=float); open(B + 'out/after4.out', 'w').write('\n'.join(lines) + '\n')

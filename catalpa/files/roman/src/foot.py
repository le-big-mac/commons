# The surveyors' unit grid by grid: over all the Roman fields of a grid at once, the spacing of the roads along each arm, and the foot it gives (spacing / 2400).
#   foot.py           (roads only; reads sheet/score_roman.py's fields and cuts the roads of each grid's fields from the kept Italian road file)
import sys, os, math, subprocess, collections
import numpy as np
RM = os.path.expanduser('~/roman/'); sys.path.insert(0, RM + 'src'); sys.path.insert(0, RM + 'sheet')
import module as M, segs as SG, score_roman as S
PBF = os.path.expanduser('~/orient/roads/work/italy-roads.osm.pbf'); W = RM + 'work/'
def spectrum(x, y, b, L, T):
    d = np.abs((b - T + 90.0) % 180.0 - 90.0); m = d <= M.TOL; t = math.radians(T); u = x[m] * math.cos(t) - y[m] * math.sin(t); return M.evenness(u, L[m]), float(L[m].sum()) / 1000.0
def best(x, y, b, L, T0, lo=690.0, hi=730.0, span=0.6, dt=0.02):
    """the largest evenness between lo and hi m, the bearing sought within `span` degrees of T0 in steps of dt: (A, spacing, bearing, km along)"""
    sel = (1.0 / M.K >= lo) & (1.0 / M.K <= hi); out = (0.0, 0.0, T0, 0.0)
    for T in np.arange(T0 - span, T0 + span + dt / 2, dt):
        A, km = spectrum(x, y, b, L, T); j = int(np.where(sel, A, -1).argmax())
        if A[j] > out[0]:
            Sp = 1.0 / M.K[j]
            if not (sel[j - 1] and sel[j + 1]): Sp = float('nan')          # the largest value lies at the edge of the band: no top inside it
            elif 0 < j < len(A) - 1:
                a0, a1, a2 = A[j - 1], A[j], A[j + 1]; den = a0 - 2 * a1 + a2
                if den < 0: Sp = 1.0 / (M.K[j] + 0.5 * (a0 - a2) / den * (M.K[1] - M.K[0]))
            out = (float(A[j]), float(Sp), float(T), km)
    return out
def main():
    F = S.fields('italy'); G = S.groups(F); print('grid | fields | bearing of the arm nearest north | spacing between the roads that run along the arm nearest north (measured east-west or nearly), A, km | spacing between those along the arm nearest east, A, km | feet (mm) from the two')
    allsp = []; multi = []; diff = []
    for g in sorted(set(G.values())):
        ks = sorted(q for q in G if G[q] == g); tn = float(np.mean([F[q]['tn'] for q in ks])); la = [q[0] / 10.0 for q in ks]; lo = [q[1] / 10.0 for q in ks]
        box = f'{min(lo):.1f},{min(la):.1f},{max(lo) + 0.1:.1f},{max(la) + 0.1:.1f}'; pbf = W + f'grid{g}.osm.pbf'; gj = W + f'grid{g}.geojsonseq'
        subprocess.run(['osmium', 'extract', '-b', box, PBF, '-o', pbf, '--overwrite'], check=True, capture_output=True); subprocess.run(['osmium', 'export', pbf, '-f', 'geojsonseq', '-o', gj, '--overwrite'], check=True, capture_output=True)
        lat, lon, b, L = SG.read(gj); os.remove(gj); os.remove(pbf); fk = M.field_key(lat, lon); keys = set(q[0] * 100000 + q[1] for q in ks); m = np.isin(fk, list(keys)); lat, lon, b, L = lat[m], lon[m], b[m].astype(float), L[m].astype(float)
        la0, lo0 = (min(la) + max(la) + 0.1) / 2, (min(lo) + max(lo) + 0.1) / 2; x, y = M.xy(lat, lon, la0, lo0)
        n = best(x, y, b, L, tn % 180.0); e = best(x, y, b, L, (tn + 90.0) % 180.0); allsp += [v for v in (n[1], e[1]) if v == v]; multi += [v for v in (n[1], e[1]) if v == v and len(ks) >= 2]; diff += [e[1] - n[1]] if (n[1] == n[1] and e[1] == e[1]) else []
        print(f'{g} | {len(ks)} | {tn:+.1f} (found {n[2]:.2f} and {e[2] - 90:.2f}) | {n[1]:.1f} m, A {n[0]:.2f}, {n[3]:.0f} km | {e[1]:.1f} m, A {e[0]:.2f}, {e[3]:.0f} km | {n[1] / 2.4:.1f} and {e[1] / 2.4:.1f}' + ('' if n[1] == n[1] and e[1] == e[1] else '  (nan: no top inside 690 to 730 m)'))
    a = np.array(allsp); print(f'all {len(a)} spacings: mean {a.mean():.1f} m, middle {np.median(a):.1f}, s.d. {a.std(ddof=1):.1f}, least {a.min():.1f}, most {a.max():.1f}; as a foot: mean {a.mean() / 2.4:.1f} mm, middle {np.median(a) / 2.4:.1f}')
    m_ = np.array(multi); print(f'the {len(m_)} spacings of the grids of two fields or more: mean {m_.mean():.1f} m (s.d. {m_.std(ddof=1):.1f}; standard error {m_.std(ddof=1) / math.sqrt(len(m_)):.1f}); as a foot {m_.mean() / 2.4:.1f} mm (standard error {m_.std(ddof=1) / math.sqrt(len(m_)) / 2.4:.1f})')
    d_ = np.array(diff); print(f'where both arms have a top inside the band ({len(d_)} grids): the spacing of the roads along the arm nearest east less that of the roads along the arm nearest north: ' + ' '.join(f'{v:+.1f}' for v in d_) + f' m; mean {d_.mean():+.1f}')
    print('for comparison: 20 actus of 120 feet of 296 mm are 710.4 m')
if __name__ == '__main__': main()

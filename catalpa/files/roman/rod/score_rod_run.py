# The sealed scoring of rod/expectations-rod.md run with another way of cutting the cells from the road files.  score_rod.py is not changed (its fingerprint is in
# SHA256SUMS-rod): this wrapper replaces only its function cut(), which asked osmium for many boxes in one pass (19 GB and more than ten minutes for the first country,
# when I stopped it at 08:14 UTC), by one that asks for one box at a time, as src/foot.py does.  The boxes, the stretches kept and every line of the scoring are the same.
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import score_rod as SRD
def cut(country, boxes):
    os.makedirs(SRD.W, exist_ok=True); out = {}
    for nm, bb in boxes.items():
        pbf = SRD.W + f'{nm}.osm.pbf'; gj = SRD.W + f'{nm}.geojsonseq'
        subprocess.run(['osmium', 'extract', '-b', ','.join(f'{v:.2f}' for v in bb), SRD.PBF.format(country), '-o', pbf, '--overwrite'], check=True, capture_output=True); subprocess.run(['osmium', 'export', pbf, '-f', 'geojsonseq', '-o', gj, '--overwrite'], check=True, capture_output=True)
        A, n = SRD.SG.collect(gj); cat = lambda v, t: np.concatenate(v) if v else np.zeros(0, t); out[nm] = (cat(A[0], np.float64), cat(A[1], np.float64), cat(A[2], np.float32).astype(float), cat(A[3], np.float32).astype(float), cat(A[4], np.int8)); os.remove(gj); os.remove(pbf)
    return out
SRD.cut = cut
if __name__ == '__main__': SRD.score()

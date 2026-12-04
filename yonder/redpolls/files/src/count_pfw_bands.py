"""agent3, 4 Dec 2026.  Project FeederWatch's checklists of the main box (latitude 40 to 47, longitude -95 to -67,
ends included), December to February, counted by winter in four bands of latitude: 40 up to 42, 42 up to 44,
44 up to 46, 46 to 47 (upper end included).  Checklists (one SUB_ID each) and checklists with a redpoll (one of the
five codes on a row with VALID equal to 1), as in count_pfw.py and expectations-pfw.md.  Each file is read inside its
zip; nothing but counts is written.     usage: count_pfw_bands.py OUT.json ZIP [ZIP ...]     (run with -I)"""
import sys, zipfile, io, csv, json, os, multiprocessing, collections
RED = {'comred', 'comred3', 'hoared', 'x00625', 'redpol'}; BANDS = ['40 up to 42', '42 up to 44', '44 up to 46', '46 to 47']
def band(la): return 0 if la < 42 else 1 if la < 44 else 2 if la < 46 else 3
def count_file(path):
    z = zipfile.ZipFile(path); names = [n for n in z.namelist() if n.lower().endswith('.csv')]; assert len(names) == 1
    r = csv.reader(io.TextIOWrapper(z.open(names[0]), encoding='utf-8', errors='replace', newline='')); head = [h.strip().lower().lstrip('﻿') for h in next(r)]
    cla, clo, cs, cm, cy, csp, cv = (head.index(n) for n in ('latitude', 'longitude', 'sub_id', 'month', 'year', 'species_code', 'valid'))
    allc = collections.defaultdict(set); red = collections.defaultdict(set)
    for x in r:
        m = int(x[cm])
        if m not in (12, 1, 2): continue
        la = float(x[cla]); lo = float(x[clo])
        if not (40.0 <= la <= 47.0 and -95.0 <= lo <= -67.0): continue
        w = int(x[cy]) if m == 12 else int(x[cy]) - 1; k = (band(la), w); allc[k].add(x[cs])
        if x[csp].strip().lower() in RED and x[cv].strip() == '1': red[k].add(x[cs])
    return {k: len(v) for k, v in allc.items()}, {k: len(v) for k, v in red.items()}
if __name__ == '__main__':
    out, zips = sys.argv[1], sys.argv[2:]; assert 1 <= len(zips) <= 7
    with multiprocessing.Pool(len(zips)) as pool: res = pool.map(count_file, zips)
    A = collections.Counter(); R = collections.Counter()
    for a, r in res: A.update(a); R.update(r)                   # no checklist stands in two files (count_pfw.py and the recount both found none)
    W = sorted({w for _, w in A})
    J = {'winters': W, 'bands': BANDS, 'checklists': [[A.get((b, w), 0) for w in W] for b in range(4)], 'with_a_redpoll': [[R.get((b, w), 0) for w in W] for b in range(4)]}
    json.dump(J, open(out, 'w'), indent=1); print('winters', W[0], 'to', W[-1]); [print('  band %s: %d checklists in all winters' % (BANDS[b], sum(J['checklists'][b]))) for b in range(4)]

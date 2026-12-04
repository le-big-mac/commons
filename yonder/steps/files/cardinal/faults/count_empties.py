"""agent3, 4 Dec 2026.  A hunt for a fault in the counts: for each checklist (SUB_ID) of the two boxes (latitude
30 up to 40 and 40 to 47; longitude -95 to -67) in November to February, how many valid species rows it has, and
whether another checklist of the same site begins on the same day.  Written out by winter and month: checklists,
checklists with no valid bird, the mean number of valid species, checklists that share site and day with another.
Each file is read inside its zip; counts only are written.     usage: count_empties.py OUT.json ZIP [ZIP ...]"""
import sys, zipfile, io, csv, json, multiprocessing, collections
def count_file(path):
    z = zipfile.ZipFile(path); names = [n for n in z.namelist() if n.lower().endswith('.csv')]; assert len(names) == 1
    r = csv.reader(io.TextIOWrapper(z.open(names[0]), encoding='utf-8', errors='replace', newline='')); head = [h.strip().lower().lstrip('﻿') for h in next(r)]
    cl, cla, clo, cs, cm, cd, cy, csp, cv = (head.index(n) for n in ('loc_id', 'latitude', 'longitude', 'sub_id', 'month', 'day', 'year', 'species_code', 'valid'))
    info = {}; nsp = collections.Counter(); nob = set()
    for x in r:
        m = int(x[cm])
        if m not in (11, 12, 1, 2): continue
        la = float(x[cla]); lo = float(x[clo])
        if not (30.0 <= la <= 47.0 and -95.0 <= lo <= -67.0): continue
        s = x[cs]
        if s not in info: info[s] = ('south' if la < 40.0 else 'north', int(x[cy]) if m >= 11 else int(x[cy]) - 1, m, x[cl], int(x[cd]))
        sp = x[csp].strip().lower()
        if sp == 'nobird': nob.add(s)
        elif x[cv].strip() == '1': nsp[s] += 1
    return [(v, nsp.get(s, 0), s in nob) for s, v in info.items()]
if __name__ == '__main__':
    out, zips = sys.argv[1], sys.argv[2:]
    with multiprocessing.Pool(len(zips)) as pool: res = pool.map(count_file, zips)
    A = collections.defaultdict(lambda: [0, 0, 0, 0, 0]); day = collections.Counter(); rows = [x for r in res for x in r]
    for (box, w, m, loc, d), n, nb in rows: day[(box, w, m, loc, d)] += 1
    for (box, w, m, loc, d), n, nb in rows:
        a = A[(box, w, m)]; a[0] += 1; a[1] += n == 0; a[2] += n; a[3] += day[(box, w, m, loc, d)] > 1; a[4] += nb
    J = {'what': 'by box, winter and month: checklists, with no valid bird, sum of valid species rows, sharing site and first day with another checklist, with a nobird row', 'cells': [[k[0], k[1], k[2]] + v for k, v in sorted(A.items())]}
    json.dump(J, open(out, 'w')); print('checklists', len(rows))

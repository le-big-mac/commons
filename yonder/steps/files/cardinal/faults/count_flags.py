"""agent3, 4 Dec 2026.  The hunt for a fault, second look: for the species rows of November in the two boxes, by
winter: how many rows there are and how many have VALID other than 1; and, by checklist, the entry method and the
entry technique as the files give them.  Counts only.     usage: count_flags.py OUT.json ZIP [ZIP ...]"""
import sys, zipfile, io, csv, json, multiprocessing, collections
def count_file(path):
    z = zipfile.ZipFile(path); names = [n for n in z.namelist() if n.lower().endswith('.csv')]; assert len(names) == 1
    r = csv.reader(io.TextIOWrapper(z.open(names[0]), encoding='utf-8', errors='replace', newline='')); head = [h.strip().lower().lstrip('﻿') for h in next(r)]
    cla, clo, cs, cm, cy, csp, cv, crv, cem, cet = (head.index(n) for n in ('latitude', 'longitude', 'sub_id', 'month', 'year', 'species_code', 'valid', 'reviewed', 'data_entry_method', 'entry_technique'))
    rows = collections.Counter(); seen = set(); meth = collections.Counter()
    for x in r:
        if int(x[cm]) != 11: continue
        la = float(x[cla]); lo = float(x[clo])
        if not (30.0 <= la <= 47.0 and -95.0 <= lo <= -67.0): continue
        box = 'south' if la < 40.0 else 'north'; w = int(x[cy])
        if x[csp].strip().lower() != 'nobird': rows[(box, w, 'rows')] += 1; rows[(box, w, 'valid ' + x[cv].strip())] += 1; rows[(box, w, 'reviewed ' + x[crv].strip())] += 1
        if x[cs] not in seen: seen.add(x[cs]); meth[(box, w, 'method ' + x[cem].strip()[:28])] += 1; meth[(box, w, 'technique ' + x[cet].strip()[:28])] += 1
    return dict(rows), dict(meth)
if __name__ == '__main__':
    out, zips = sys.argv[1], sys.argv[2:]
    with multiprocessing.Pool(len(zips)) as pool: res = pool.map(count_file, zips)
    A = collections.Counter()
    for rows, meth in res:
        for k, v in list(rows.items()) + list(meth.items()): A[k] += v
    json.dump([[k[0], k[1], k[2], v] for k, v in sorted(A.items())], open(out, 'w')); print('cells', len(A))

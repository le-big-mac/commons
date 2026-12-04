"""agent3, 4 Dec 2026.  The second count for expectations-2.md: the main box (latitude 40 to 47, longitude -95 to
-67, ends included), December to February, by winter: all checklists; the checklists with each of ten further
birds (a row with one of its codes and VALID equal to 1); the mean of EFFORT_HRS_ATLEAST over the checklists that
have one; and, for two birds, counts within the same sites: for each pair of neighbouring winters, the sites
(LOC_ID) with a checklist in both, and among those sites' checklists the number with the bird in each winter.
Each file is read inside its zip; no site's or checklist's name is written, only counts.
usage: count_steps2.py OUT.json ZIP [ZIP ...]     (run with -I)"""
import sys, zipfile, io, csv, json, multiprocessing, collections
BIRDS = {'blue jay': ['blujay'], 'red-bellied woodpecker': ['rebwoo'], 'brown creeper': ['brncre'], 'european starling': ['eursta'], 'house sparrow': ['houspa'], 'rock pigeon': ['rocpig', 'rocpig1'], 'american crow': ['amecro'],
         'american goldfinch': ['amegfi'], 'dark-eyed junco': ['daejun', 'slcjun', 'daejun1', 'orejun', 'pisjun', 'whwjun', 'gyhjun', 'daejun8', 'daejun4', 'rebjun1'], 'american tree sparrow': ['amtspa'],
         'northern cardinal': ['norcar', 'norcar1'], 'white-breasted nuthatch': ['whbnut', 'whbnut2']}
WITHIN = ('northern cardinal', 'white-breasted nuthatch'); CODE = {c: b for b, cc in BIRDS.items() for c in cc}; assert len(CODE) == sum(len(v) for v in BIRDS.values())
def count_file(path):
    z = zipfile.ZipFile(path); names = [n for n in z.namelist() if n.lower().endswith('.csv')]; assert len(names) == 1
    r = csv.reader(io.TextIOWrapper(z.open(names[0]), encoding='utf-8', errors='replace', newline='')); head = [h.strip().lower().lstrip('﻿') for h in next(r)]
    cl, cla, clo, cs, cm, cy, csp, cv, ce = (head.index(n) for n in ('loc_id', 'latitude', 'longitude', 'sub_id', 'month', 'year', 'species_code', 'valid', 'effort_hrs_atleast'))
    loc = collections.defaultdict(dict); eff = collections.defaultdict(dict); has = collections.defaultdict(set)
    for x in r:
        m = int(x[cm])
        if m not in (12, 1, 2): continue
        la = float(x[cla]); lo = float(x[clo])
        if not (40.0 <= la <= 47.0 and -95.0 <= lo <= -67.0): continue
        w = int(x[cy]) if m == 12 else int(x[cy]) - 1; s = x[cs]; loc[w][s] = x[cl]
        try: eff[w][s] = float(x[ce])
        except ValueError: pass
        b = CODE.get(x[csp].strip().lower())
        if b is not None and x[cv].strip() == '1': has[(b, w)].add(s)
    out = {}
    for w in loc:
        sites = {b: collections.defaultdict(lambda: [0, 0]) for b in WITHIN}
        for b in WITHIN:
            hb = has.get((b, w), set())
            for s, l in loc[w].items():
                sites[b][l][0] += 1; sites[b][l][1] += s in hb
        out[w] = {'n': len(loc[w]), 'with': {b: len(has.get((b, w), ())) for b in BIRDS}, 'eff_sum': sum(eff[w].values()), 'eff_n': len(eff[w]), 'eff_values': dict(collections.Counter(eff[w].values())), 'sites': {b: dict(sites[b]) for b in WITHIN}}
    return out
if __name__ == '__main__':
    out, zips = sys.argv[1], sys.argv[2:]; assert 1 <= len(zips) <= 7
    with multiprocessing.Pool(len(zips)) as pool: res = pool.map(count_file, zips)
    M = {}
    for r in res:
        for w, d in r.items():
            assert w not in M or M[w]['n'] < 50 or d['n'] < 50, w               # a winter lies in one file (but for a handful of checklists at a file's edge)
            if w not in M or d['n'] > M[w]['n']: M[w] = d
    W = sorted(M); J = {'winters': W, 'checklists': [M[w]['n'] for w in W], 'codes': BIRDS, 'with': {b: [M[w]['with'][b] for w in W] for b in BIRDS},
                        'effort_mean': [M[w]['eff_sum'] / M[w]['eff_n'] if M[w]['eff_n'] else None for w in W], 'effort_checklists': [M[w]['eff_n'] for w in W], 'effort_values': sorted({v for w in W for v in M[w]['eff_values']}), 'within': {}}
    for b in WITHIN:
        rows = []
        for w in W[:-1]:
            a, c = M[w]['sites'][b], M[w + 1]['sites'][b] if w + 1 in M else {}; both = [l for l in a if l in c]
            rows.append({'winters': [w, w + 1], 'sites_in_both': len(both), 'checklists': [sum(a[l][0] for l in both), sum(c[l][0] for l in both)], 'with': [sum(a[l][1] for l in both), sum(c[l][1] for l in both)]})
        J['within'][b] = rows
    json.dump(J, open(out, 'w'), indent=1); print('winters', W[0], 'to', W[-1], '| checklists', sum(J['checklists']), '| effort values', J['effort_values'])

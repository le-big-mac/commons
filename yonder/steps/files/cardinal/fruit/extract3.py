"""agent3, 4 Dec 2026.  extract2.py with other birds, for the sheet on the fruit-eaters (expectations-fruit.md): the
cardinal again as a check, nine birds not counted before, three controls.  As extract2.py: extract.py with two things more: the day of the month and the
state or province (SUBNATIONAL1_CODE, as a running number with a list of the codes).  The rest is extract.py word
for word: from Project FeederWatch's raw checklists (the seven zips, each read inside its zip, never
unpacked) takes, for every checklist (one SUB_ID) of the main box (latitude 40 to 47, longitude -95 to -67, ends
included) in November to April: its site (LOC_ID, turned into a running number), winter (November and December of
year w, January to April of w + 1), month, the three things the checklist says of itself (SNOW_DEP_ATLEAST,
EFFORT_HRS_ATLEAST, and how many of the four half-days DAY1_AM, DAY1_PM, DAY2_AM, DAY2_PM are 1), and for each of
thirteen birds (named in BIRDS below) whether the checklist has a row with one of the bird's codes and VALID equal to 1.
What it writes is PRIVATE (a row for each checklist; a site is somebody's garden): OUT.npz and nothing else.
usage: extract3.py OUT.npz ZIP [ZIP ...]     (run with -I; one process a file, at most seven)"""
import sys, zipfile, io, csv, multiprocessing, collections
import numpy as np
BIRDS = {'northern cardinal': ['norcar', 'norcar1'], 'american robin': ['amerob', 'amerob1', 'amerob3'], 'northern mockingbird': ['normoc'], 'eastern bluebird': ['easblu', 'easblu1'], 'cedar waxwing': ['cedwax'],
         'northern flicker': ['norfli', 'yesfli', 'resfli', 'rxyfli'], 'carolina wren': ['carwre', 'carwre1'], 'yellow-rumped warbler': ['yerwar', 'myrwar', 'audwar', 'yerwar3'], 'hermit thrush': ['herthr', 'herthr3'],
         'pileated woodpecker': ['pilwoo'], 'downy woodpecker': ['dowwoo'], 'house sparrow': ['houspa'], 'american goldfinch': ['amegfi']}
NAMES = list(BIRDS); CODE = {c: i for i, b in enumerate(NAMES) for c in BIRDS[b]}; assert len(CODE) == sum(len(v) for v in BIRDS.values())
MONTHS = (11, 12, 1, 2, 3, 4)
def val(s):                                  # a class value as the file writes it; -1 where the file gives none
    s = s.strip()
    if s in ('', 'NA', 'NaN', 'nan', 'NULL'): return -1.0
    try: return float(s)
    except ValueError: return -2.0           # something else: counted and shown
def count_file(path):
    z = zipfile.ZipFile(path); names = [n for n in z.namelist() if n.lower().endswith('.csv')]; assert len(names) == 1
    r = csv.reader(io.TextIOWrapper(z.open(names[0]), encoding='utf-8', errors='replace', newline='')); head = [h.strip().lower().lstrip('﻿') for h in next(r)]
    need = ('loc_id', 'latitude', 'longitude', 'sub_id', 'month', 'year', 'species_code', 'valid', 'effort_hrs_atleast', 'snow_dep_atleast', 'day1_am', 'day1_pm', 'day2_am', 'day2_pm', 'day', 'subnational1_code')
    for n in need: assert head.count(n) == 1, (path, n)
    cl, cla, clo, cs, cm, cy, csp, cv, ce, csn, d1, d2, d3, d4, cd, cst = (head.index(n) for n in need)
    info = {}; bits = collections.defaultdict(int); differ = 0; rows = 0
    for x in r:
        rows += 1; m = int(x[cm])
        if m not in MONTHS: continue
        la = float(x[cla]); lo = float(x[clo])
        if not (40.0 <= la <= 47.0 and -95.0 <= lo <= -67.0): continue
        w = int(x[cy]) if m >= 11 else int(x[cy]) - 1; s = x[cs]
        hd = [x[k].strip() for k in (d1, d2, d3, d4)]; half = sum(h == '1' for h in hd) if all(h in ('0', '1') for h in hd) else -1
        rec = (x[cl], w, m, val(x[csn]), val(x[ce]), half, int(x[cd]), x[cst].strip())
        old = info.get(s)
        if old is None: info[s] = rec
        elif old != rec: differ += 1
        b = CODE.get(x[csp].strip().lower())
        if b is not None and x[cv].strip() == '1': bits[s] |= 1 << b
    return path, rows, differ, [(s,) + rec + (bits.get(s, 0),) for s, rec in info.items()]
if __name__ == '__main__':
    out, zips = sys.argv[1], sys.argv[2:]; assert 1 <= len(zips) <= 7 and out.endswith('.npz')
    with multiprocessing.Pool(len(zips)) as pool: res = pool.map(count_file, zips)
    seen = {}; twice = 0
    for path, rows, differ, recs in res:
        print('%s: rows %d; checklists kept %d; checklists whose rows differ in what they say of themselves: %d' % (path.split('/')[-1], rows, len(recs), differ))
        for rec in recs:
            if rec[0] in seen: twice += 1
            else: seen[rec[0]] = rec[1:]
    print('checklists found in two files:', twice); site = {}; n = len(seen)
    A = {k: np.zeros(n, dtype=t) for k, t in (('site', np.int32), ('winter', np.int16), ('month', np.int8), ('snow', np.float32), ('effort', np.float32), ('half', np.int8), ('birds', np.int32), ('day', np.int8), ('state', np.int16))}; states = {}
    for i, (loc, w, m, sn, e, half, day, st, b) in enumerate(seen.values()):
        A['site'][i] = site.setdefault(loc, len(site)); A['winter'][i] = w; A['month'][i] = m; A['snow'][i] = sn; A['effort'][i] = e; A['half'][i] = half; A['birds'][i] = b; A['day'][i] = day; A['state'][i] = states.setdefault(st, len(states))
    np.savez_compressed(out, names=np.array(NAMES), state_codes=np.array(list(states)), **A)
    print('checklists', n, '| sites', len(site), '| winters', int(A['winter'].min()), 'to', int(A['winter'].max()), '| states and provinces', len(states))

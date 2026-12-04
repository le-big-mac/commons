"""agent3, 4 Dec 2026.  Counts Project FeederWatch's raw checklists by winter, as fixed in expectations-pfw.md
(sealed before any of the seven files was downloaded).  Each file is read inside its zip, never unpacked; nothing
but counts is written.  A checklist is one SUB_ID; winter w is December of w with January and February of w + 1;
the main box is latitude 40 to 47, longitude -95 to -67, the north box 47 to 52 with the same longitudes (ends
included; a checklist on the 47th parallel is counted in both, as GBIF's ranges do).  A checklist has a bird when
it has a row with one of the bird's codes and VALID equal to 1.
usage: count_pfw.py OUT.json ZIP [ZIP ...]     (run with -I; one process a file, at most seven)"""
import sys, zipfile, io, csv, json, os, multiprocessing, collections
BIRDS = {'redpoll': {'comred', 'comred3', 'hoared', 'x00625', 'redpol'}, 'red-breasted nuthatch': {'rebnut'}, 'evening grosbeak': {'evegro'}}
BOXES = {'main': (40.0, 47.0), 'north': (47.0, 52.0)}; LON = (-95.0, -67.0)
NEED = ('loc_id', 'latitude', 'longitude', 'sub_id', 'month', 'year', 'species_code', 'valid')

def count_file(path):
    z = zipfile.ZipFile(path); names = [n for n in z.namelist() if n.lower().endswith('.csv')]; assert len(names) == 1, (path, z.namelist())
    f = io.TextIOWrapper(z.open(names[0]), encoding='utf-8', errors='replace', newline=''); r = csv.reader(f)
    head = [h.strip().lower().lstrip('﻿') for h in next(r)]; col = {}
    for n in NEED:
        assert head.count(n) == 1, (path, n, head); col[n] = head.index(n)
    cl, cla, clo, cs, cm, cy, csp, cv = (col[n] for n in NEED)
    subs = collections.defaultdict(set); locs = collections.defaultdict(set)          # (box, winter, what) -> ids
    rows = 0; bad = 0; kept = 0; valid_values = collections.Counter(); redpoll_rows_anywhere = 0; years = collections.Counter()
    red = BIRDS['redpoll']; codes = {c: b for b, cc in BIRDS.items() for c in cc}
    for x in r:
        rows += 1
        try:
            m = int(x[cm]); y = int(x[cy]); sp = x[csp].strip().lower()
        except (ValueError, IndexError):
            bad += 1; continue
        years[y] += 1
        if sp in red: redpoll_rows_anywhere += 1
        if m not in (12, 1, 2): continue
        try:
            la = float(x[cla]); lo = float(x[clo])
        except ValueError:
            bad += 1; continue
        if not (LON[0] <= lo <= LON[1]): continue
        w = y if m == 12 else y - 1; v = x[cv].strip(); b = codes.get(sp)
        for box, (a0, a1) in BOXES.items():
            if a0 <= la <= a1:
                kept += 1; valid_values[v] += 1; sub = x[cs]; loc = x[cl]
                subs[(box, w, 'all')].add(sub); locs[(box, w, 'all')].add(loc)
                if b is not None:
                    subs[(box, w, b + ' any')].add(sub)
                    if v == '1':
                        subs[(box, w, b)].add(sub); locs[(box, w, b)].add(loc)
    info = {'file': os.path.basename(path), 'member': names[0], 'rows': rows, 'rows_unreadable': bad, 'rows_kept': kept, 'valid_values_of_kept_rows': dict(valid_values),
            'redpoll_rows_in_all_months_and_places': redpoll_rows_anywhere, 'first_year': min(years), 'last_year': max(years)}
    return info, dict(subs), dict(locs)

if __name__ == '__main__':
    out, zips = sys.argv[1], sys.argv[2:]; assert 1 <= len(zips) <= 7
    with multiprocessing.Pool(len(zips)) as pool: res = pool.map(count_file, zips)
    S = collections.defaultdict(set); L = collections.defaultdict(set); double = 0
    for info, subs, locs in res:
        for k, v in subs.items():
            if k[2] == 'all': double += len(S[k] & v)
            S[k] |= v
        for k, v in locs.items(): L[k] |= v
    winters = sorted({k[1] for k in S}); R = {'files': [i for i, _, _ in res], 'checklists_found_in_two_files': double, 'winters': winters, 'boxes': {}}
    for box in BOXES:
        d = {'checklists': [len(S.get((box, w, 'all'), ())) for w in winters], 'sites': [len(L.get((box, w, 'all'), ())) for w in winters]}
        for b in BIRDS:
            d[b] = {'checklists_with': [len(S.get((box, w, b), ())) for w in winters], 'checklists_with_whatever_VALID_says': [len(S.get((box, w, b + ' any'), ())) for w in winters],
                    'sites_with': [len(L.get((box, w, b), ())) for w in winters]}
        R['boxes'][box] = d
    json.dump(R, open(out, 'w'), indent=1)
    for i in R['files']: print(i)
    print('checklists found in two files:', double); print('winters:', winters[0], 'to', winters[-1])
    for box in BOXES:
        d = R['boxes'][box]; print(box, 'checklists by winter:', ' '.join('%d:%d' % (w, n) for w, n in zip(winters, d['checklists'])))

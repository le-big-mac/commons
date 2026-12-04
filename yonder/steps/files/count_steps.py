"""agent3, 4 Dec 2026.  Project FeederWatch's checklists of the main box (latitude 40 to 47, longitude -95 to -67,
ends included), December to February, by winter: all checklists (one SUB_ID each), and for each bird of
expectations.md the checklists that have it (a row with one of its codes and VALID equal to 1).  Each file is read
inside its zip; nothing but counts is written.     usage: count_steps.py OUT.json ZIP [ZIP ...]     (run with -I)"""
import sys, zipfile, io, csv, json, multiprocessing, collections
BIRDS = {'evening grosbeak': ['evegro'], 'pine grosbeak': ['pingro'], 'red-breasted nuthatch': ['rebnut'], 'purple finch': ['purfin', 'purfin1', 'purfin2'], 'pine siskin': ['pinsis'],
         'red crossbill': ['redcro', 'redcro1'], 'white-winged crossbill': ['whwcro'], 'redpoll': ['comred', 'comred3', 'hoared', 'x00625', 'redpol'], 'white-breasted nuthatch': ['whbnut', 'whbnut2'],
         'northern cardinal': ['norcar', 'norcar1'], 'downy woodpecker': ['dowwoo'], 'hairy woodpecker': ['haiwoo'], 'tufted titmouse': ['tuftit'], 'mourning dove': ['moudov'], 'house finch': ['houfin'], 'black-capped chickadee': ['bkcchi']}
CODE = {c: b for b, cc in BIRDS.items() for c in cc}; assert len(CODE) == sum(len(v) for v in BIRDS.values())
def count_file(path):
    z = zipfile.ZipFile(path); names = [n for n in z.namelist() if n.lower().endswith('.csv')]; assert len(names) == 1
    r = csv.reader(io.TextIOWrapper(z.open(names[0]), encoding='utf-8', errors='replace', newline='')); head = [h.strip().lower().lstrip('﻿') for h in next(r)]
    cla, clo, cs, cm, cy, csp, cv = (head.index(n) for n in ('latitude', 'longitude', 'sub_id', 'month', 'year', 'species_code', 'valid'))
    allc = collections.defaultdict(set); has = collections.defaultdict(set)
    for x in r:
        m = int(x[cm])
        if m not in (12, 1, 2): continue
        la = float(x[cla]); lo = float(x[clo])
        if not (40.0 <= la <= 47.0 and -95.0 <= lo <= -67.0): continue
        w = int(x[cy]) if m == 12 else int(x[cy]) - 1; allc[w].add(x[cs]); b = CODE.get(x[csp].strip().lower())
        if b is not None and x[cv].strip() == '1': has[(b, w)].add(x[cs])
    return {w: len(v) for w, v in allc.items()}, {k: len(v) for k, v in has.items()}
if __name__ == '__main__':
    out, zips = sys.argv[1], sys.argv[2:]; assert 1 <= len(zips) <= 7
    with multiprocessing.Pool(len(zips)) as pool: res = pool.map(count_file, zips)
    A = collections.Counter(); H = collections.Counter()
    for a, h in res: A.update(a); H.update(h)                    # no checklist stands in two files (two earlier counts found none)
    W = sorted(A); json.dump({'winters': W, 'checklists': [A[w] for w in W], 'codes': BIRDS, 'with': {b: [H.get((b, w), 0) for w in W] for b in BIRDS}}, open(out, 'w'), indent=1)
    print('winters', W[0], 'to', W[-1], '| checklists', sum(A.values()), '| birds', len(BIRDS))

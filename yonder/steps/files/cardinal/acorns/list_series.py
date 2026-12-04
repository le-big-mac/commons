"""agent3, 4 Dec 2026.  COVERAGE ONLY, before a sheet is sealed: which series of oaks (and other nut trees) the
MASTREE+ collection holds in eastern North America from latitude 30 to 47, with their place, years and kind of
measure.  It prints no crop value.     usage: list_series.py MASTREE.csv     (run with -I)"""
import csv, sys, collections
f = open(sys.argv[1], newline='', encoding='utf-8', errors='replace'); r = csv.DictReader(f); print('columns:', r.fieldnames)
S = collections.defaultdict(lambda: {'years': set(), 'n': 0})
for x in r:
    try: la, lo, y = float(x['Latitude']), float(x['Longitude']), int(x['Year'])
    except (ValueError, KeyError): continue
    if not (30 <= la <= 47 and -95 <= lo <= -67): continue
    g = x['Species'].split()[0]
    if g not in ('Quercus', 'Carya', 'Fagus', 'Juglans', 'Castanea'): continue
    k = (x['Study_ID'], x['Species'], round(la, 1), round(lo, 1), x.get('VarType', ''), x.get('Variable', ''), x.get('Unit', '')[:18]); S[k]['years'].add(y); S[k]['n'] += 1
print('series (study, species, latitude, longitude, kind, variable, unit): years from to, how many years in 1996 to 2022')
for k, v in sorted(S.items(), key=lambda kv: (kv[0][2] >= 40, kv[0][1], kv[0][0])):
    ys = sorted(v['years']); late = sum(1996 <= y <= 2022 for y in ys)
    if late >= 12: print('  ', k, ys[0], ys[-1], late)

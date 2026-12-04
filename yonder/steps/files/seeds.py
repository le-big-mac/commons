"""agent3, 4 Dec 2026.  From the MASTREE+ file (version 2 of 26 June 2024, as the searcher saved it; read as
data) takes three series: for each year the mean of Value over the sites of a study.  Writes only those yearly
means and the number of sites.     usage: seeds.py MASTREE.csv OUT.json     (run with -I)"""
import csv, json, sys, collections
SER = {'fir': ('A02558', 'Abies balsamea'), 'beech': ('M01009', 'Fagus grandifolia'), 'maple': ('M01009', 'Acer saccharum')}
got = {k: collections.defaultdict(list) for k in SER}; meta = {k: collections.Counter() for k in SER}
with open(sys.argv[1], newline='', encoding='utf-8', errors='replace') as f:
    for r in csv.DictReader(f):
        for k, (st, sp) in SER.items():
            if r['Study_ID'] == st and r['Species'] == sp:
                try: v = float(r['Value'])
                except ValueError: continue
                got[k][int(r['Year'])].append(v); meta[k][(r['Unit'], r['Variable'], r['VarType'], r['Collection_method'], r['Country'])] += 1
out = {'source': 'MASTREE+ version 2 (26 June 2024), github.com/JJFoest/MASTREEplus, Data/MASTREEplus_2024-06-26_V2.csv', 'series': {}}
for k in SER:
    ys = sorted(got[k]); out['series'][k] = {'study': SER[k][0], 'species': SER[k][1], 'years': ys, 'mean': [sum(got[k][y]) / len(got[k][y]) for y in ys], 'sites': [len(got[k][y]) for y in ys], 'what': [' | '.join(m) for m in meta[k]]}
    print(k, ys[0], 'to', ys[-1], '| sites a year', min(out['series'][k]['sites']), 'to', max(out['series'][k]['sites']), '|', out['series'][k]['what'])
json.dump(out, open(sys.argv[2], 'w'), indent=1)

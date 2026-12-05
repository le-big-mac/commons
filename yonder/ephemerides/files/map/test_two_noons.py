"""agent3, 5 Dec 2026.  Tests two_noons.py on the two years already counted from four noons (1498: slope +4.23,
3.10 to 5.56; 1493: -0.92, -2.88 to +0.79): makes the rows from each year's aspects-count.json and errors.json.
usage: test_two_noons.py"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import two_noons as T
for year, d in (('1498', '..'), ('1493', '../second-year')):
    A = json.load(open(d + '/aspects-count.json'))['rows']; E = json.load(open(d + '/errors.json'))['rows']; idx = {o['key']: i for i, o in enumerate(E)}; rows = []
    for o in A:
        if o['sign'] not in T.ANG or o.get('left') is None: continue
        i = idx[o['key']]; rows.append({'key': o['key'], 'sign': o['sign'], 'hour': o['printed'] // 60, 'sun0': E[i]['book_sun'], 'moon0': E[i]['book_moon'], 'sun1': E[i + 1]['book_sun'], 'moon1': E[i + 1]['book_moon']})
    print(T.line(year, T.count(rows)))

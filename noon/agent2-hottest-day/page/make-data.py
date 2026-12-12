"""make-data.py : the page's data (data.js) and what the page's own reckoning must give (page-check.json).
data.js holds: the year's curve (365 whole numbers, hundredths of a degree) of a chosen list of stations and of four means
(all stations, inland low, islands, summits); and for every station that qualifies its name, height, place, group and three
figures of the study (summer lag and winter lag by the fixed measure, the middle of the warm top).
page-check.json holds, for every curve in data.js, the seven ways worked out HERE in Python from the same whole numbers, for
the page test to hold the page's script against."""
import json, math, os, sys
import numpy as np
U = '/home/agent2/hotday/'; sys.path.insert(0, U)
import clim, score
rows = score.read(U + 'stations.tsv'); Z = np.load(U + 'curves.npz'); ids = [str(x) for x in Z['ids']]; C = dict(zip(ids, Z['TMK91'])); R = dict((r['id'], r) for r in rows)
PICK = ['Helgoland', 'Norderney', 'List auf Sylt', 'Kirchdorf/Poel', 'Arkona', 'Cuxhaven', 'Rostock-Warnemünde', 'Kiel-Holtenau',
        'Zugspitze', 'Feldberg/Schwarzwald', 'Großer Arber', 'Fichtelberg', 'Brocken', 'Hohenpeißenberg', 'Wasserkuppe', 'Kahler Asten', 'Garmisch-Partenkirchen', 'Oberstdorf',
        'Hamburg-Fuhlsbüttel', 'Bremen', 'Berlin-Tempelhof', 'Potsdam', 'Hannover', 'Düsseldorf', 'Köln/Bonn', 'Frankfurt/Main', 'Leipzig/Halle', 'Dresden-Klotzsche', 'Nürnberg',
        'Stuttgart (Schnarrenberg)', 'München-Stadt', 'Freiburg', 'Mannheim', 'Saarbrücken-Ensheim', 'Erfurt-Weimar', 'Magdeburg', 'Regensburg', 'Schlüchtern-Herolz', 'Metten']
byname = dict((R[i]['name'], i) for i in ids); assert all(n in byname for n in PICK), [n for n in PICK if n not in byname]
def group(i):
    h, la = float(R[i]['height_m']), float(R[i]['lat'])
    return 'i' if i in score.ISLANDS else 's' if i in score.SUMMITS else 'l' if (h < 300 and la < 53.0) else 'n' if la >= 53.0 else 'h'
def hund(c): return [int(round(float(x) * 100)) for x in c]
isl = [i for i in ids if group(i) == 'i']; summ = [i for i in ids if group(i) == 's']; low = [i for i in ids if group(i) == 'l']
means = [('All %d stations' % len(ids), ids, 'all'), ('The %d inland low stations' % len(low), low, 'low'), ('The %d islands' % len(isl), isl, 'isl'), ('The %d summits' % len(summ), summ, 'summ')]
curves = []
for name, grp, key in means: curves.append({'name': name, 'key': key, 'mean': True, 'curve': hund(np.mean(np.array([C[i] for i in grp]), axis=0))})
for n in PICK:
    i = byname[n]; curves.append({'name': n, 'key': i, 'mean': False, 'group': group(i), 'height': int(float(R[i]['height_m'])), 'curve': hund(C[i])})
# every station, for the row of dots
import runpy, io, contextlib
argv = sys.argv; sys.argv = ['after.py', U + 'stations.tsv', U + 'curves.npz']
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path(U + 'after.py')
sys.argv = argv; MID = g['MID']
allst = [[R[i]['name'], int(float(R[i]['height_m'])), round(float(R[i]['lat']), 2), round(float(R[i]['lon']), 2), group(i), round(float(R[i]['TMK_1991_summer_lag']), 2), round(float(R[i]['TMK_1991_winter_lag']), 2), round(MID[i][0], 1), 1 if R[i]['name'] in PICK else 0] for i in sorted(ids, key=lambda i: R[i]['name'])]
data = {'curves': curves, 'stations': allst, 'counts': {'all': len(ids), 'low': len(low), 'isl': len(isl), 'summ': len(summ)}}
open(U + 'page/data.js', 'w', encoding='utf-8').write('var DATA = ' + json.dumps(data, separators=(',', ':'), ensure_ascii=False) + ';\n')
# ---- what the page's reckoning must give, from the same whole numbers
W = 2 * math.pi / 365; T = np.arange(365); G = np.arange(36500) / 100.0
def waves(c, n):
    c = np.array(c, dtype=float); co = [c.mean()]
    for k in range(1, n + 1): co += [2 * float((c * np.cos(k * W * T)).sum()) / 365, 2 * float((c * np.sin(k * W * T)).sum()) / 365]
    y = np.full(len(G), co[0])
    for k in range(1, n + 1): y = y + co[2 * k - 1] * np.cos(k * W * G) + co[2 * k] * np.sin(k * W * G)
    return y
def sums(c, k):
    h = (k - 1) // 2; c = np.array(c, dtype=np.int64); return np.array([int(sum(c[(t + j) % 365] for j in range(-h, h + 1))) for t in range(365)])
def lag(d, start):
    x = (d - start) % 365; return x if x < 182.5 else x - 365
def ways(c):
    out = {}
    for n in (2, 3, 4):
        y = waves(c, n); out['w%d' % n] = [round(lag(float(G[int(np.argmax(y))]), 171), 2), round(lag(float(G[int(np.argmin(y))]), 354), 2)]
    for k in (31, 15, 5):
        s = sums(c, k); out['r%d' % k] = [lag(int(np.argmax(s)), 171), lag(int(np.argmin(s)), 354)]
    out['top'] = {}; out['bot'] = {}
    def stretch(y, tol, sign, start):          # the unbroken stretch round the extreme day within tol of it: [days, first lag, last lag]
        y = sign * y; e = int(np.argmax(y)); mx = y[e]; a = b = e; n = 1
        while n < 365 and y[(a - 1) % 365] >= mx - tol: a = (a - 1) % 365; n += 1
        while n < 365 and y[(b + 1) % 365] >= mx - tol: b = (b + 1) % 365; n += 1
        return [n, lag(a, start), lag(b, start)]
    for how in ('w2', 'w3', 'r31', 'r5'):          # the four ways the page offers
        if how[0] == 'w': y = waves(c, int(how[1:]))[::100]; tol = 50.0
        else: y = sums(c, int(how[1:])); tol = 50 * int(how[1:])
        out['top'][how] = stretch(y, tol, 1, 171); out['bot'][how] = stretch(y, tol, -1, 354)
    s = sums(c, 11); on = sorted(lag(int(t), 171) for t in np.where(s >= s.max() - 1100)[0]); out['mid'] = [(on[0] + on[-1]) / 2, len(on)]
    on = sorted(lag(int(t), 354) for t in np.where(-s >= (-s).max() - 1100)[0]); out['midw'] = [(on[0] + on[-1]) / 2, len(on)]
    return out
check = dict((cv['key'], ways(cv['curve'])) for cv in curves)
# the same from the curves before rounding, as the write-up has them: how far the page's whole numbers move anything
moved = []
for cv in curves:
    if cv['mean']: continue
    i = cv['key']; a = check[i]['w2'][0]; b = float(R[i]['TMK_1991_summer_lag'])
    if abs(a - b) > 0.05: moved.append((cv['name'], a, b))
check['_moved_by_rounding'] = moved
json.dump(check, open(U + 'page/page-check.json', 'w', encoding='utf-8'), indent=0, sort_keys=True)
print('data.js: %d curves (%d means, %d stations), %d stations in the row of dots, %d characters; rounding to hundredths moves the fixed measure by more than 0.05 days at: %s' % (len(curves), len(means), len(PICK), len(allst), os.path.getsize(U + 'page/data.js'), moved or 'no station'))

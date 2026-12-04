# A second pass over the seven files by other logic than build_compact.py (every row judged on its own, lines split on
# commas, sets of checklists), to compare with the compact file: used checklists and checklists with each bird,
# by winter and month.   usage: check_counts.py RAW_DIR COMPACT_NPZ
import sys, os, zipfile, io, csv, time
from collections import Counter
import numpy as np

raw, npz = sys.argv[1], sys.argv[2]
CARD = {'norcar', 'norcar1'}
JUNC = {'daejun', 'slcjun', 'daejun1', 'orejun', 'pisjun', 'whwjun', 'gyhjun', 'daejun8', 'daejun4', 'rebjun1'}
BIRDS = CARD | JUNC


def isnum(s):
    if s == 'NA' or s == '':
        return False
    try:
        float(s)
    except ValueError:
        return False
    return True


used_n = Counter(); card_n = Counter(); junc_n = Counter(); snowy_n = Counter()
odd = 0
t0 = time.time()
for name in sorted(os.listdir(raw)):
    if not name.endswith('.zip'):
        continue
    wm = {}            # used checklist -> (winter, month, snow above 0)
    hascard = set(); hasjunc = set()
    with zipfile.ZipFile(os.path.join(raw, name)) as z:
        with z.open(z.infolist()[0]) as f:
            t = io.TextIOWrapper(f, encoding='utf-8', errors='replace', newline='')
            head = t.readline().rstrip('\r\n').split(',')
            c = {h: i for i, h in enumerate(head)}
            cLat, cLon, cSub, cMon, cYr = c['LATITUDE'], c['LONGITUDE'], c['SUB_ID'], c['Month'], c['Year']
            cSp, cVal, cEff, cSnow = c['SPECIES_CODE'], c['VALID'], c['EFFORT_HRS_ATLEAST'], c['SNOW_DEP_ATLEAST']
            for line in t:
                a = line.rstrip('\r\n').split(',')
                if len(a) != len(head):
                    odd += 1
                    a = next(csv.reader([line]))
                sp = a[cSp]
                if sp in BIRDS and a[cVal] == '1':
                    (hascard if sp in CARD else hasjunc).add(a[cSub])
                mo = a[cMon]
                if mo == '11' or mo == '12':
                    w = int(a[cYr])
                elif mo == '1' or mo == '2':
                    w = int(a[cYr]) - 1
                else:
                    continue
                if w < 1994 or w > 2023:
                    continue
                if not (isnum(a[cSnow]) and isnum(a[cEff])):
                    continue
                try:
                    la = float(a[cLat]); lo = float(a[cLon])
                except ValueError:
                    continue
                if la < 40 or la > 47 or lo < -95 or lo > -67:
                    continue
                wm[a[cSub]] = (w, int(mo), float(a[cSnow]) > 0)
    for sid, (w, m, sn) in wm.items():
        used_n[(w, m)] += 1
        if sn:
            snowy_n[(w, m)] += 1
        if sid in hascard:
            card_n[(w, m)] += 1
        if sid in hasjunc:
            junc_n[(w, m)] += 1
    print(name, 'used checklists Nov-Feb so far', sum(used_n.values()), f'{time.time() - t0:.0f} s', flush=True)
print('lines that did not split into 24 fields on commas:', odd)

z = np.load(npz)
month = z['month'].astype(int); winter = z['winter'].astype(int)
u = np.isfinite(z['snow']) & np.isfinite(z['effort']) & np.isin(month, [11, 12, 1, 2])
bad = 0
for w in range(1994, 2024):
    for m in (11, 12, 1, 2):
        s = u & (winter == w) & (month == m)
        mine = (int(s.sum()), int(z['card'][s].sum()), int(z['junc'][s].sum()), int((z['snow'][s] > 0).sum()))
        other = (used_n[(w, m)], card_n[(w, m)], junc_n[(w, m)], snowy_n[(w, m)])
        if mine != other:
            bad += 1
            print('DIFFER', w, m, 'compact', mine, 'second pass', other)
print('winter-months compared: 120; differing:', bad)
print('totals (used, with cardinal, with junco, with snow): compact',
      int(u.sum()), int(z['card'][u].sum()), int(z['junc'][u].sum()), int((z['snow'][u] > 0).sum()),
      '; second pass', sum(used_n.values()), sum(card_n.values()), sum(junc_n.values()), sum(snowy_n.values()))

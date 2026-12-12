# groups.py LISTING.html STATIONS.txt : the groups of stations that the sealed lines name, printed from the weather service's
# own list of stations (heights, latitudes, names: nothing measured), to be held against the sheet's words before the seal.
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clim, score
st = clim.stations(sys.argv[2]); t = open(sys.argv[1], encoding='utf-8', errors='replace').read()
ids = sorted(set(m.group(1) for m in re.finditer(r'tageswerte_KL_(\d{5})_(\d{8})_(\d{8})_hist\.zip', t) if m.group(2) <= '19910101' and m.group(3) >= '20201231'))
print('%d stations have a file whose name covers 1991 to 2020 (whether they qualify, the measuring will say)' % len(ids))
print('21 June is day %d of the 365, 21 December day %d (1 January is day 0); day 0 is %s, day 58 %s, day 59 %s, day 364 %s' % (clim.JUN21, clim.DEC21, clim.DAYS[0], clim.DAYS[58], clim.DAYS[59], clim.DAYS[364]))
for title, group in (('ISLANDS', score.ISLANDS), ('SUMMITS', score.SUMMITS)):
    print('%s (%d named in the scorer):' % (title, len(group)))
    for sid, name in sorted(group.items(), key=lambda kv: kv[1]):
        ok = sid in ids and st[sid][3] == name
        print('   %s %-22s %5d m  %.2f N %.2f E  %s  %s' % (sid, name, st[sid][0], st[sid][1], st[sid][2], st[sid][4], 'in the list of files, under this name' if ok else 'NOT AMONG THE FILES OR ANOTHER NAME: ' + st[sid][3]))
low = [i for i in ids if i not in score.ISLANDS and st[i][0] < 300 and st[i][1] < 53.0]
print('INLAND AND LOW (under 300 m, south of 53 degrees north, not an island): %d stations; the lowest five and the highest five by height, the five most northern:' % len(low))
for i in sorted(low, key=lambda i: st[i][0])[:5] + sorted(low, key=lambda i: st[i][0])[-5:] + sorted(low, key=lambda i: -st[i][1])[:5]:
    print('   %s %-28s %5d m  %.2f N %.2f E  %s' % (i, st[i][3], st[i][0], st[i][1], st[i][2], st[i][4]))
rest = [i for i in ids if i not in low and i not in score.ISLANDS and i not in score.SUMMITS]
north = [i for i in rest if st[i][1] >= 53.0]; high = [i for i in rest if st[i][1] < 53.0]
print('IN NO GROUP: %d stations: %d north of 53 degrees (not islands), %d south of it at 300 m or more (not summits; heights %d to %d m)' % (len(rest), len(north), len(high), min(st[i][0] for i in high), max(st[i][0] for i in high)))
south = [i for i in ids if i not in score.ISLANDS and st[i][1] < 53.0]
print('LINE 8 takes the %d stations south of 53 degrees north that are not islands (heights %d to %d m)' % (len(south), min(st[i][0] for i in south), max(st[i][0] for i in south)))
hi = sorted((i for i in ids if i not in score.SUMMITS), key=lambda i: -st[i][0])[:3]
print('the three highest stations that are NOT among the summits: ' + '; '.join('%s %d m' % (st[i][3], st[i][0]) for i in hi))

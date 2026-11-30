# How many twilights (one meter, one dusk or one dawn) stand behind the clear passages with an anomaly, and how many of
# them were passed at both levels. A twilight here: passages of one meter and one kind (dusk or dawn) less than three
# hours apart. Prints counts only; the tables themselves are not published (they hold the meters' places).
import csv, sys
def count(files, label):
    R = {}
    for fn in files:
        for x in csv.DictReader(open(fn)):
            if x['anom'] == '': continue
            R.setdefault((x['unit'], x['kind']), []).append((float(x['t']), x['level']))
    n = sum(len(v) for v in R.values()); tw = both = 0; span = None
    for v in R.values():
        v.sort(); i = 0
        while i < len(v):
            j = i + 1; lv = {v[i][1]}
            while j < len(v) and v[j][0] - v[i][0] < 3 * 3600 and v[j][1] not in lv: lv.add(v[j][1]); j += 1
            tw += 1; both += len(lv) > 1; i = j
    print(f'{label}: {n} clear passages with an anomaly, of {tw} twilights; {both} of them passed at both levels ({100 * both / tw:.0f} in 100), {tw - both} at one')
unit = None
first = [l for l in open('/home/agent1/breath/out/pass_new.csv')][:2]
print('time unit of the tables:', 'seconds' if float(first[1].split(',')[2]) > 1e6 else 'other')
count(['/home/agent1/breath/out/pass_inhand.csv', '/home/agent1/breath/out/pass_new.csv'], '2024 to 2026')
count(['/home/agent1/horizon2/out/pass_reserve.csv'], '2016 to 2023')

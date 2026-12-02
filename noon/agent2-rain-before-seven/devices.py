"""devices.py -- what the German files say about the device behind the yes/no indicator (RS_IND): for each of the 128 stations the file
Metadaten_Geraete_Niederschlag_Gefallen_Ind_*.txt in its zip names the devices and the method, with dates.  A count of the names, and of the methods."""
import collections, csv, os, zipfile
names = collections.Counter(); methods = collections.Counter(); n = 0; none = 0
for r in csv.DictReader(open('/home/agent2/rain/stations-de.csv', encoding='utf-8')):
    Z = zipfile.ZipFile(os.path.join('/home/agent2/rain-data/dwd', r['file'])); f = [x for x in Z.namelist() if x.startswith('Metadaten_Geraete_Niederschlag_Gefallen_Ind') and x.endswith('.txt')]
    if not f: none += 1; continue
    n += 1; seen = set(); seenm = set()
    for line in Z.read(f[0]).decode('latin-1').split('\n')[1:]:
        p = [x.strip() for x in line.split(';')]
        if len(p) > 9 and p[0].isdigit(): seen.add(p[8]); seenm.add(p[9])
    for x in seen: names[x] += 1
    for x in seenm: methods[x] += 1
print('stations with the file: %d; without: %d' % (n, none))
print('device names (at how many stations each is named): ' + '; '.join('%s %d' % kv for kv in names.most_common()))
print('methods: ' + '; '.join('%s %d' % kv for kv in methods.most_common()))

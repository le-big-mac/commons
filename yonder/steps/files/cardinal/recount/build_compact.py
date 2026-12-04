# One pass over the seven zipped CSVs (read inside the zip, nothing unpacked): one row a checklist into a compact file.
# usage: build_compact.py RAW_DIR OUT_NPZ [ROW_LIMIT_PER_FILE]   (with a row limit nothing is written: a trial)
import sys, os, zipfile, io, csv, time
from array import array
from collections import Counter
import numpy as np

raw, out = sys.argv[1], sys.argv[2]
limit = int(sys.argv[3]) if len(sys.argv) > 3 else None

EXPECT = ['LOC_ID', 'LATITUDE', 'LONGITUDE', 'SUBNATIONAL1_CODE', 'ENTRY_TECHNIQUE', 'SUB_ID', 'OBS_ID', 'Month', 'Day',
          'Year', 'PROJ_PERIOD_ID', 'SPECIES_CODE', 'alt_full_spp_code', 'HOW_MANY', 'PLUS_CODE', 'VALID', 'REVIEWED',
          'DAY1_AM', 'DAY1_PM', 'DAY2_AM', 'DAY2_PM', 'EFFORT_HRS_ATLEAST', 'SNOW_DEP_ATLEAST', 'Data_Entry_Method']
MONTHS = {'11': 11, '12': 12, '1': 1, '2': 2, '3': 3, '4': 4}
CARD = frozenset(('norcar', 'norcar1'))
JUNC = frozenset(('daejun', 'slcjun', 'daejun1', 'orejun', 'pisjun', 'whwjun', 'gyhjun', 'daejun8', 'daejun4', 'rebjun1'))

idx = {}          # SUB_ID -> row number of an accepted checklist (in box, months Nov-Apr, winters 1994-2023)
rejected = {}     # SUB_ID -> hash of its describing fields, for checklists not accepted
hashes = array('q')
loc = array('i'); state = array('h'); month = array('b'); winter = array('h')
snow = array('d'); effort = array('d'); half = array('b'); card = array('b'); junc = array('b')
filecode = array('b')
loc_code = {}; state_code = {}
raw_snow = Counter(); raw_effort = Counter(); raw_day = Counter(); raw_valid_bird = Counter()
othermonths = Counter(); alike = Counter()
n_incons = 0; n_rej_incons = 0; n_bad = 0; n_crossfile = 0
incons_fields = Counter()
NAN = float('nan')


def num(s):
    try:
        v = float(s)
    except ValueError:
        return NAN
    return v


t0 = time.time()
names = sorted(n for n in os.listdir(raw) if n.endswith('.zip'))
assert len(names) == 7, names
for fi, name in enumerate(names):
    with zipfile.ZipFile(os.path.join(raw, name)) as z:
        infos = z.infolist()
        assert len(infos) == 1, infos
        with z.open(infos[0]) as f:
            t = io.TextIOWrapper(f, encoding='utf-8', errors='replace', newline='')
            r = csv.reader(t)
            head = next(r)
            assert head == EXPECT, head
            nrows = 0; nnew = 0; nshort = 0
            for row in r:
                nrows += 1
                if limit is not None and nrows > limit:
                    break
                if len(row) != 24:
                    nshort += 1
                    continue
                ms = row[7]
                sid = row[5]
                key = hash((row[0], row[1], row[2], row[3], ms, row[9], row[17], row[18], row[19], row[20], row[21], row[22]))
                i = idx.get(sid)
                if i is None:
                    rj = rejected.get(sid)
                    if rj is not None:
                        if rj != key:
                            n_rej_incons += 1
                        continue
                    m = MONTHS.get(ms)
                    if m is None:
                        othermonths[ms] += 1
                        rejected[sid] = key
                        continue
                    try:
                        lat = float(row[1]); lon = float(row[2]); y = int(row[9])
                    except ValueError:
                        n_bad += 1
                        rejected[sid] = key
                        continue
                    w = y if m >= 11 else y - 1
                    if not (40.0 <= lat <= 47.0 and -95.0 <= lon <= -67.0 and 1994 <= w <= 2023):
                        rejected[sid] = key
                        continue
                    i = len(hashes)
                    idx[sid] = i
                    hashes.append(key)
                    lc = loc_code.get(row[0])
                    if lc is None:
                        lc = len(loc_code); loc_code[row[0]] = lc
                    sc = state_code.get(row[3])
                    if sc is None:
                        sc = len(state_code); state_code[row[3]] = sc
                    loc.append(lc); state.append(sc); month.append(m); winter.append(w)
                    raw_snow[row[22]] += 1; raw_effort[row[21]] += 1
                    snow.append(num(row[22])); effort.append(num(row[21]))
                    d = row[17:21]
                    for v in d:
                        raw_day[v] += 1
                    dv = [num(v) for v in d]
                    if all(v == 0.0 or v == 1.0 for v in dv):
                        half.append(int(sum(dv)))
                    else:
                        half.append(5)
                    card.append(0); junc.append(0); filecode.append(fi)
                    nnew += 1
                else:
                    if hashes[i] != key:
                        n_incons += 1
                    if filecode[i] != fi:
                        n_crossfile += 1
                sp = row[11]
                if sp in CARD:
                    raw_valid_bird[('card', row[15])] += 1
                    if row[15] == '1':
                        card[i] = 1
                elif sp in JUNC:
                    raw_valid_bird[('junc', sp, row[15])] += 1
                    if row[15] == '1':
                        junc[i] = 1
                elif sp.startswith('norcar') or 'jun' in sp:
                    alike[sp] += 1
    print(f'{name}: rows {nrows}, new accepted checklists {nnew}, short rows {nshort}, '
          f'accepted so far {len(hashes)}, not accepted so far {len(rejected)}, {time.time() - t0:.0f} s', flush=True)

print('rows of an accepted checklist whose describing fields differ from its first row:', n_incons)
print('rows of a not-accepted checklist whose describing fields differ from its first row:', n_rej_incons)
print('rows of an accepted checklist that stand in another file than its first row:', n_crossfile)
print('first rows with unreadable latitude, longitude or year (in a Nov-Apr month):', n_bad)
print('first rows by other month strings:', sorted(othermonths.items()))
print('raw snow strings (by checklist):', sorted(raw_snow.items()))
print('raw effort strings (by checklist):', sorted(raw_effort.items()))
print('raw day strings (by checklist-field):', sorted(raw_day.items()))
print('VALID strings on the birds\' rows:', sorted(raw_valid_bird.items()))
print('codes that look alike but are not in the lists (rows in accepted checklists):', sorted(alike.items()))
print('states:', sorted(state_code))
print('accepted checklists:', len(hashes), 'sites:', len(loc_code))

if limit is None:
    states = [None] * len(state_code)
    for k, v in state_code.items():
        states[v] = k
    np.savez(out, loc=np.frombuffer(loc, dtype=np.int32), state=np.frombuffer(state, dtype=np.int16),
             month=np.frombuffer(month, dtype=np.int8), winter=np.frombuffer(winter, dtype=np.int16),
             snow=np.frombuffer(snow, dtype=np.float64), effort=np.frombuffer(effort, dtype=np.float64),
             half=np.frombuffer(half, dtype=np.int8), card=np.frombuffer(card, dtype=np.int8),
             junc=np.frombuffer(junc, dtype=np.int8), states=np.array(states))
    print('written', out, os.path.getsize(out), 'bytes')
print(f'done in {time.time() - t0:.0f} s')

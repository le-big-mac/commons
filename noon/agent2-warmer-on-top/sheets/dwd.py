"""dwd.py -- reading the German weather service's hourly air temperatures (opendata.dwd.de, CC BY 4.0; an untrusted archive: its files are read as text, nothing
is run).  A station's archive holds the values (produkt_tu_stunde_*.txt: STATIONS_ID;MESS_DATUM;QN_9;TT_TU;RF_TU;eor, MESS_DATUM as YYYYMMDDHH, a missing
value -999) and Metadaten_Parameter_tu_stunde_*.txt, which says for each span of dates whether the hours are given "in MEZ" (Central European Time, one
hour ahead of UTC) or "in UTC".  The spans differ from station to station and change back and forth, so every hour is put on ONE clock here: hours since
1 January 1900, 0 h UTC.  A day on which one span ends and a span of the OTHER clock begins is left out (its clock cannot be told); where two lines fall on one instant
(a span on UTC followed by one on MEZ), the first is kept and the case is counted.
series(ZIP) -> (dict hour -> temperature, counts)."""
import datetime, re, zipfile
EPOCH = datetime.datetime(1900, 1, 1)
def _day(s): return datetime.date(int(s[:4]), int(s[4:6]), int(s[6:8]))
def clock_spans(z):
    name = next(n for n in z.namelist() if n.startswith('Metadaten_Parameter_tu_stunde_') and n.endswith('.txt')); spans = []
    for line in z.read(name).decode('latin-1').split('\n'):
        p = [x.strip() for x in line.split(';')]
        if len(p) > 8 and p[4] == 'TT_TU':
            assert 'Stundenwerte in MEZ' in p[8] or 'Stundenwerte in UTC' in p[8], p[8]; spans.append((_day(p[1]), _day(p[2]), 'MEZ' if 'in MEZ' in p[8] else 'UTC'))
    assert spans; return sorted(spans)
def series(path):
    z = zipfile.ZipFile(path); spans = clock_spans(z); name = next(n for n in z.namelist() if n.startswith('produkt_tu_stunde_')); out = {}; n = miss = odd = nospan = twice = differ = 0
    lines = z.read(name).decode('latin-1').split('\n'); head = [x.strip() for x in lines[0].split(';')]; assert head[:4] == ['STATIONS_ID', 'MESS_DATUM', 'QN_9', 'TT_TU'], head
    for line in lines[1:]:
        p = line.split(';')
        if len(p) < 4: continue
        n += 1; d = p[1].strip(); t = float(p[3])
        if t <= -990: miss += 1; continue
        day = datetime.date(int(d[:4]), int(d[4:6]), int(d[6:8])); clocks = set(c for a, b, c in spans if a <= day <= b)
        if not clocks: nospan += 1; continue
        if len(clocks) > 1: odd += 1; continue
        h = int((datetime.datetime(day.year, day.month, day.day, int(d[8:10])) - EPOCH).total_seconds() // 3600) - (1 if clocks == {'MEZ'} else 0)
        if h in out:          # where a span on UTC is followed by a span on MEZ, the last hour of the one and the first of the other are one instant
            twice += 1; differ += out[h] != t; continue
        out[h] = t
    return out, {'lines': n, 'missing': miss, 'on_a_day_of_two_clocks': odd, 'on_a_day_of_no_span': nospan, 'one_instant_twice': twice, 'of_them_with_two_values': differ, 'kept': len(out), 'spans': [(str(a), str(b), c) for a, b, c in spans]}
def when(h):
    """the hour h (UTC, since 1900) as (year, month, day, hour) by the clock of Central European Time, with no summer time"""
    t = EPOCH + datetime.timedelta(hours=h + 1); return t.year, t.month, t.day, t.hour

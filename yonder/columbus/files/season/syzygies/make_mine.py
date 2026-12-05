"""agent3, 5 Dec 2026.  My own reading of Regiomontanus's Ephemerides (the edition for 1489 to 1506) at the new Moon
of each of the twelve months that hold an eclipse of the Moon: the day, hours and minutes of the conjunction from
the page of aspects, and the Sun's and the Moon's place at the noon of that day and at the next noon from the
month's page.  I read them from pictures (looks/sunNNN.jpg, looks/rows-N.jpg) after the sheet of expectations was
sealed and before the blind second reader was launched; I kept the reading off the disk until that reader's report
had come and was saved, so that it could not be seen, and typed it here then.  Every Sun's sign is taken from the
date and not from the page (the symbol stands outside the rows I looked at); the Moon's signs are from the page.
Writes transcription-mine.json and hours-mine.json.
rows: month picture, day, Sun's sign, degrees, minutes, Moon's sign, degrees, minutes."""
import json
SIGNS = 'Ari Tau Gem Can Leo Vir Lib Sco Sag Cap Aqu Pis'.split()
ROWS = """
1489-12 21 Cap* 9 27   Sag 28 44
1489-12 22 Cap* 10 28  Cap 12 32
1490-06 17 Can* 4 26   Gem 27 21
1490-06 18 Can* 5 23   Can 9 32
1490-11 11 Sco* 28 17  Sco 14 48
1490-11 12 Sco* 29 18  Sco 29 31
1493-04 15 Tau* 4 33   Ari 24 7
1493-04 16 Tau* 5 31   Tau 8 21
1494-03 7  Pis* 26 14  Pis 24 35
1494-03 8  Pis* 27 13  Ari 9 11
1494-09 29 Lib* 15 0   Lib 13 55
1494-09 30 Lib* 16 0   Lib 25 56
1497-01 3  Cap* 23 3   Cap 20 26
1497-01 4  Cap* 24 5   Aqu 2 23
1500-11 21 Sag* 9 4    Sag 8 36
1500-11 22 Sag* 10 5   Sag 22 55
1501-05 16 Gem* 4 20   Tau 26 13
1501-05 17 Gem* 5 18   Gem 8 55
1502-10 30 Sco* 16 11  Sco 9 11
1502-10 31 Sco* 17 12  Sco 21 12
1504-02 15 Pis* 5 54   Aqu 28 42
1504-02 16 Pis* 6 54   Pis 11 47
1505-08 28 Vir* 13 50  Vir 4 1
1505-08 29 Vir* 14 49  Vir 18 29
"""
HOURS = """
1489-12 21 19 57  55
1490-06 17 15 11  71
1490-11 11 23 52  81
1493-04 15 18 45  151
1494-03 7  2 41   177
1494-09 29 2 31   189
1497-01 3  5 28   257
1500-11 21 0 58   361
1501-05 16 16 32  377
1502-10 30 15 29  415
1504-02 15 14 6   455
1505-08 28 17 24  495
"""
rows = []
for ln in ROWS.strip().splitlines():
    p, d, ss, sd, sm, ms, md, mm = ln.split(); star = ss.endswith('*'); ss = ss.rstrip('*'); assert ss in SIGNS and ms in SIGNS and 0 <= int(sd) < 30 and 0 <= int(sm) < 60 and 0 <= int(md) < 30 and 0 <= int(mm) < 60
    rows.append({'page': p, 'day': int(d), 'sun_sign': ss, 'sun_sign_from_date': star, 'sun_deg': int(sd), 'sun_min': int(sm), 'moon_sign': ms, 'moon_deg': int(md), 'moon_min': int(mm)})
assert len(rows) == 24 and all(rows[k]['page'] == rows[k + 1]['page'] and rows[k + 1]['day'] == rows[k]['day'] + 1 for k in range(0, 24, 2))
hours = []
for ln in HOURS.strip().splitlines():
    p, d, h, m, leaf = ln.split(); assert 0 <= int(h) < 24 and 0 <= int(m) < 60; hours.append({'key': '%s-%02d' % (p, int(d)), 'page': p, 'day': int(d), 'kind': 'conjunction', 'hour': int(h), 'minute': int(m), 'leaf': int(leaf)})
assert len(hours) == 12 and [h['key'] for h in hours] == ['%s-%02d' % (rows[k]['page'], rows[k]['day']) for k in range(0, 24, 2)]
json.dump(rows, open('transcription-mine.json', 'w'), indent=1); json.dump({'note': "The Ephemerides' hours of the new Moon in the twelve months of the eclipses: my reading of the pages of aspects (the leaf is the scan's).", 'rows': hours}, open('hours-mine.json', 'w'), indent=1)
print('rows: %d; new Moons: %d' % (len(rows), len(hours)))

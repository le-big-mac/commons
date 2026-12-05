"""agent3, 5 Dec 2026.  My own reading of Regiomontanus's Ephemerides (the edition for 1489 to 1506) on the days of twelve
eclipses of the Moon: the Sun's and the Moon's place at the noon of the day named by the Calendar and at the next
noon, typed from pictures of the month pages before any second reader was launched and before any place of the sky
was reckoned.  A sign marked * I took from the date and not from the page (the symbol stands outside the rows I
looked at).  Writes transcription-mine.json.
rows: month picture, day, Sun's sign, degrees, minutes, Moon's sign, degrees, minutes."""
import json
SIGNS = 'Ari Tau Gem Can Leo Vir Lib Sco Sag Cap Aqu Pis'.split()
ROWS = """
1489-12 7  Sag* 25 6   Gem 16 47
1489-12 8  Sag* 26 7   Gem 29 8
1490-06 2  Gem 20 12   Sag 14 19
1490-06 3  Gem 21 9    Sag 28 49
1490-11 26 Sag* 13 35  Gem 5 18
1490-11 27 Sag* 14 37  Gem 17 10
1493-04 1  Ari 20 59   Lib 14 30
1493-04 2  Ari 21 58   Lib 26 34
1494-03 21 Ari* 10 1   Lib 3 16
1494-03 22 Ari* 11 0   Lib 15 8
1494-09 14 Lib 0 9     Pis 19 20
1494-09 15 Lib 1 9     Ari 3 35
1497-01 18 Aqu* 8 20   Leo 4 24
1497-01 19 Aqu* 9 21   Leo 19 6
1500-11 5  Sco* 22 46  Tau 16 8
1500-11 6  Sco* 23 47  Tau 28 32
1501-05 2  Tau 20 57   Sco 11 50
1501-05 3  Tau 21 55   Sco 25 5
1502-10 15 Sco 1 4     Ari 24 8
1502-10 16 Sco 2 4     Tau 8 46
1504-02 29 Pis 19 52   Vir 12 56
1504-03 1  Pis 20 51   Vir 25 51
1505-08 14 Vir 0 14    Aqu 26 25
1505-08 15 Vir 1 12    Pis 8 23
"""
out = []
for ln in ROWS.strip().splitlines():
    f = ln.split(); assert len(f) == 8, ln; ss = f[2].rstrip('*'); assert ss in SIGNS and f[5] in SIGNS
    out.append(dict(page=f[0], day=int(f[1]), sun_sign=ss, sun_sign_from_date=f[2].endswith('*'), sun_deg=int(f[3]), sun_min=int(f[4]), moon_sign=f[5], moon_deg=int(f[6]), moon_min=int(f[7])))
assert len(out) == 24; json.dump(out, open('transcription-mine.json', 'w'), indent=1); print('%d rows written; %d Sun signs taken from the date' % (len(out), sum(r['sun_sign_from_date'] for r in out)))

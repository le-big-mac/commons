"""made_up.py -- the ruler of the sheet's scorer: made-up archives in the weather service's own form (the values file and the file that says which spans of
dates are on MEZ and which on UTC; a few values missing), put through dwd.py and score.py.  Two worlds, 1951 to 2025, whose answers are known by how
they are made; the scorer's verdicts must be the ones written here.
  The foot: 8 + 10 cos(year) + 4 cos(day) degrees.  The summit: the foot less a gap that goes with the month; on chosen days and hours the foot PLUS a lead instead.
World A (every line should HOLD): gaps largest in May and smallest in December and January; Z: a lead of 6 on 5 and 15 January and December from 5 to
  8 o'clock and on 25 December at 7; F: on 1 to 5 January and December all day and on 6 to 8 from 5 to 8; B: on 1 to 3 all day and on 4 and 5 from
  6 to 8.  So: Z warmer on top at 7 o'clock in January on 2 days of 31; F in January 132 hours of 744; B 78 of 744.
World B (every line should FAIL): gaps large and largest in September; a lead of 15 on 1 to 10 July all day, alike for all three pairs."""
import datetime, math, os, shutil, subprocess, sys, zipfile
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import dwd
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.expanduser('~/zug-data/made-up/'); EPOCH = datetime.datetime(1900, 1, 1)
H0 = int((datetime.datetime(1951, 1, 1) - EPOCH).total_seconds() // 3600); H1 = int((datetime.datetime(2025, 12, 31, 22) - EPOCH).total_seconds() // 3600)
SWITCH = datetime.date(1995, 1, 1)          # the made-up archives are stamped in MEZ before this day and in UTC from it on
GA = {'Z': [9, 9.5, 11, 12.5, 13, 12.8, 12.5, 12, 11.5, 11, 10, 9], 'F': [5.5, 6, 7.5, 9, 9.5, 9.3, 9, 8.5, 8, 7, 6, 5.5], 'B': [4.5, 5, 6, 7, 7.5, 7.3, 7, 6.8, 6.5, 6, 5, 4.5]}
GB = {k: [16, 16, 16, 16, 16, 16, 16, 16, 17, 16, 16, 16] for k in 'ZFB'}
def lead_a(key, m, d, hr):
    if m not in (12, 1): return 0
    if key == 'Z': return 6 if (d in (5, 15) and 5 <= hr <= 8) or (m == 12 and d == 25 and hr == 7) else 0
    if key == 'F': return 6 if d <= 5 or (6 <= d <= 8 and 5 <= hr <= 8) else 0
    return 6 if d <= 3 or (4 <= d <= 5 and 6 <= hr <= 8) else 0
def lead_b(key, m, d, hr): return 15 if m == 7 and d <= 10 else 0
IDS = {'Z': ('05792', '01550'), 'F': ('01346', '01443'), 'B': ('00722', '05490')}
def write(folder, sid, values):
    os.makedirs(folder + sid); rows = ['STATIONS_ID;MESS_DATUM;QN_9;TT_TU;RF_TU;eor']
    for h, t in values:
        utc = EPOCH + datetime.timedelta(hours=h); stamp = utc + datetime.timedelta(hours=1) if (utc + datetime.timedelta(hours=1)).date() < SWITCH else utc
        if stamp.date() == SWITCH - datetime.timedelta(days=1) or stamp.date() == SWITCH: continue          # the days at the switch are left out of the made-up files
        rows.append('%11d;%s;%5d;%7.1f;%7.1f;eor' % (int(sid), stamp.strftime('%Y%m%d%H'), 5, -999.0 if h % 5003 == 0 else t, 80.0))
    meta = 'Stations_ID;Von_Datum;Bis_Datum;Stationsname;Parameter;Parameterbeschreibung;Einheit;Datenquelle (Strukturversion=SV);Zusatz-Info;Besonderheiten;Literaturhinweis;eor;\n'
    meta += '%s;19510101;19941231;made up;TT_TU;Lufttemperatur;°C;made up;Stundenwerte in MEZ;;;eor;\n%s;19950101;20251231;made up;TT_TU;Lufttemperatur;°C;made up;Stundenwerte in UTC;;;eor;\n' % (int(sid), int(sid))
    with zipfile.ZipFile(folder + sid + '/made-up_%s.zip' % sid, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('produkt_tu_stunde_19510101_20251231_%s.txt' % sid, '\r\n'.join(rows) + '\r\n'); z.writestr('Metadaten_Parameter_tu_stunde_%s.txt' % sid, meta.encode('latin-1'))
def world(name, gaps, lead):
    folder = OUT + name + '/'; shutil.rmtree(folder, ignore_errors=True)
    for key in 'ZFB':
        foot, top = [], []
        for h in range(H0, H1 + 1):
            y, m, d, hr = dwd.when(h); doy = datetime.date(y, m, d).timetuple().tm_yday; f = round(8 + 10 * math.cos(2 * math.pi * (doy - 200) / 365.25) + 4 * math.cos(2 * math.pi * (hr - 15) / 24), 1)
            L = lead(key, m, d, hr); foot.append((h, f)); top.append((h, round(f + L if L else f - gaps[key][m - 1], 1)))          # on a day and hour with a lead the summit is that much WARMER than the foot
        write(folder, IDS[key][0], top); write(folder, IDS[key][1], foot)
    r = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'score.py'), folder], capture_output=True, text=True); assert r.returncode == 0, r.stderr[-600:]
    return r.stdout
ok = True
for name, gaps, lead, want in (('A', GA, lead_a, 'HELD'), ('B', GB, lead_b, 'FAILED')):
    out = world(name, gaps, lead); got = [l.split(': ')[1].split(' |')[0] for l in out.split('\n') if l.startswith('LINE ')]; print('world %s (every line should be %s):' % (name, want)); print('   ' + '\n   '.join(out.strip().split('\n')))
    if got != [want] * 13: ok = False; print('   NOT AS EXPECTED: ' + ' '.join('%d:%s' % (i + 1, g) for i, g in enumerate(got) if g != want))
print('RULER: the scorer\'s verdicts on the two made-up worlds are %s' % ('as expected' if ok else 'NOT as expected')); sys.exit(0 if ok else 1)

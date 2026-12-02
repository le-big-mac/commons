"""test-load-ww.py -- load_ww.py on a MADE-UP file whose answers I know, before any real file is read: a code at every hour of 2000; raining (61) at
the report of 06 UTC (seven by German standard time) every day; at 10 UTC (eleven) on odd days; on even days the report at 10 UTC says 'rain in the
past hour, none now' (21); an instrument's rain (161) at 14 UTC every day and an instrument's 'in the past hour' (123) at 15 UTC; 'not reported'
(-1) at 02 UTC every day.  So: by the look, P(not raining at eleven | raining at seven) is the share of even days; by the hour, 0."""
import datetime, os, sys, zipfile
sys.path.insert(0, '/home/agent2/rain'); sys.path.insert(0, '/home/agent2/rain/ww')
import rain as R, load_ww as W
D = '/home/agent2/rain-data/made-up-files'; bad = 0
def must(what, got, want):
    global bad; ok = abs(got - want) < 1e-9; bad += not ok; print('%-86s %s (got %s, must be %s)' % (what, 'ok' if ok else 'WRONG', round(got, 4), round(want, 4)))
days = [datetime.date(2000, 1, 1) + datetime.timedelta(d) for d in range(366)]; even = sum(1 for d in days if d.day % 2 == 0) / 366.0
rows = ['STATIONS_ID;MESS_DATUM;QN_8;  WW;WW_Text;eor']
for d in days:
    for H in range(24):
        c = -1 if H == 2 else 61 if H == 6 else (61 if d.day % 2 == 1 else 21) if H == 10 else 161 if H == 14 else 123 if H == 15 else 2
        rows.append('        999;%s%02d;    1;%4d;some words; with a semicolon;eor' % (d.strftime('%Y%m%d'), H, c))
zp = os.path.join(D, 'made-up-ww.zip'); Z = zipfile.ZipFile(zp, 'w'); Z.writestr('produkt_ww_stunde_made_up.txt', '\n'.join(rows) + '\n'); Z.close()
import load as L
now, hour, kept = W.germany_ww(zp); h, m, y = L.clock('Europe/Berlin', L.N0, L.N1)
must('the year counts', len(kept), 1)
must('hours known in 2000 (23 a day: one is "not reported")', int((now >= 0).sum()), 366 * 23)
must('look: P(not raining at eleven | raining at seven) = share of even days', R.share(R.after(now, h, 'looks', 7, 4)), even)
must('look: mornings raining at seven', R.after(now, h, 'looks', 7, 4)[0], 366)
must('hour: wet by the report at seven, the report at twelve dry: 1 (nothing at 11 UTC)', R.share(R.after(hour, h, 'sums', 7, 4)), 1.0)
must('hour: wet by the report at seven, the report at eleven dry (wait 3): 0 (now or in the past hour, every day)', R.share(R.after(hour, h, 'sums', 7, 3)), 0.0)
must('look: an instrument\'s rain at three in the afternoon (14 UTC), cases', R.after(now, h, 'looks', 15, 1)[0], 366)
must('look: an hour later the instrument says "in the past hour": not raining now: 1', R.share(R.after(now, h, 'looks', 15, 1)), 1.0)
must('hour: the same hour later is wet by the hour: 0', R.share(R.after(hour, h, 'sums', 15, 0)), 0.0)
must('wet share by the look: 2.5 reports a day of 23', float((now == 1).sum()) / (now >= 0).sum(), (366 * 2 + sum(1 for d in days if d.day % 2 == 1)) / (366 * 23.0))
print('TEST OF THE LOADER OF WEATHER REPORTS: %d wrong' % bad)

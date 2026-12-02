"""test-load.py -- the loaders (load.py) and the measures (rain.py) on MADE-UP files whose answer I know, before the seal.
A made-up German file: precipitation every day of 2000 in the hour stamped 06 UTC (ten to six till ten to seven by German standard time: 'before
seven'), every day in the hour stamped 10 UTC (the hour BEFORE eleven: must not matter), and on odd days of the month in the hour stamped 11 UTC
(the hour AFTER eleven).  So P(D(11) | W(7)) must be the share of even days, and P(D(10) | W(7)) must be nought (the hour after ten is wet every day).
A made-up British file: a synoptic report at every hour of 2000; raining (code 61) at 07:00 every day, at 11:00 on odd days; an airfield report at
ten to eleven that says rain every day (must be passed over: the synoptic report at the hour comes first); and, in a second station, NO synoptic
report at 11:00, so that the airfield report at ten to eleven is taken: raining every day at eleven."""
import calendar, datetime, gzip, os, sys, zipfile
sys.path.insert(0, '/home/agent2/rain')
import load as L, rain as R
D = '/home/agent2/rain-data/made-up-files'; bad = 0
def must(what, got, want):
    global bad; ok = abs(got - want) < 1e-9; bad += not ok; print('%-74s %s (got %s, must be %s)' % (what, 'ok' if ok else 'WRONG', round(got, 4), round(want, 4)))
days = [datetime.date(2000, 1, 1) + datetime.timedelta(d) for d in range(366)]; even = sum(1 for d in days if d.day % 2 == 0) / 366.0
# Germany
rows = ['STATIONS_ID;MESS_DATUM;QN_8;  R1;RS_IND;WRTR;eor']
for d in days:
    for H in range(24):
        w = 1 if H in (6, 10) or (H == 11 and d.day % 2 == 1) else 0
        rows.append('      99999;%s%02d;    3;   %s;   %d;-999;eor' % (d.strftime('%Y%m%d'), H, '1.0' if w else '0.0', w))
zp = os.path.join(D, 'made-up-de.zip'); Z = zipfile.ZipFile(zp, 'w'); Z.writestr('produkt_rr_stunde_made_up.txt', '\n'.join(rows) + '\n'); Z.close()
w, h, m, y = L.germany(zp)
must('Germany: P(D(11) | W(7)) = share of even days', R.share(R.after(w, h, 'sums', 7, 4)), even)
must('Germany: mornings with rain before seven', R.after(w, h, 'sums', 7, 4)[0], 366)
must('Germany: P(D(10) | W(7)) = 0 (the hour after ten is wet every day)', R.share(R.after(w, h, 'sums', 7, 3)), 0.0)
must('Germany: P(D(9) | W(7)) = 1', R.share(R.after(w, h, 'sums', 7, 2)), 1.0)
must('Germany, May to September only: mornings', R.after(w, h, 'sums', 7, 4, months=[5, 6, 7, 8, 9], month=m)[0], 153)
w2, h2, m2, y2 = L.germany(zp, summer=True)      # by the clock: in summer the stamp 06 UTC is eight o'clock, 05 UTC is seven
must('Germany, clock with summer time: mornings with rain "before seven"', R.after(w2, h2, 'sums', 7, 4)[0], sum(1 for d in days if not (datetime.date(2000, 3, 26) <= d < datetime.date(2000, 10, 29))))
w3, h3, m3, y3 = L.germany(zp, amount=True)
must('Germany, by amount (0.1 mm or more): P(D(11) | W(7))', R.share(R.after(w3, h3, 'sums', 7, 4)), even)
# Britain
def line(d, hhmm, typ, add):
    s = [' '] * 105; s[0:4] = '0000'; s[4:10] = '999990'; s[10:15] = '99999'; s[15:23] = d.strftime('%Y%m%d'); s[23:27] = hhmm; s[41:46] = typ
    return ''.join(s) + 'ADD' + add + '\n'
for usaf, synop11 in (('999990', True), ('999991', False)):
    with gzip.open(os.path.join(D, '%s-99999-2000.gz' % usaf), 'wt', encoding='latin-1') as f:
        for d in days:
            for H in range(24):
                if H == 11 and not synop11: pass
                else: f.write(line(d, '%02d00' % H, 'FM-12', 'MW1%02d1' % (61 if H == 7 or (H == 11 and d.day % 2 == 1) else 2)))
                if H == 10: f.write(line(d, '1050', 'FM-15', 'MW1611'))
                if H == 3: f.write(line(d, '0320', 'FM-15', 'MW1611'))        # a report at twenty past: never taken
w, h, m, y, kept = L.britain(D, '999990')
must('Britain: the year counts', len(kept), 1)
must('Britain: P(not raining at 11 | raining at 7) = share of even days', R.share(R.after(w, h, 'looks', 7, 4)), even)
must('Britain: mornings', R.after(w, h, 'looks', 7, 4)[0], 366)
must('Britain: P(not raining at 10 | raining at 7) = 1', R.share(R.after(w, h, 'looks', 7, 3)), 1.0)
w, h, m, y, kept = L.britain(D, '999991')
must('Britain, no synoptic report at 11: the airfield report at 10:50 is taken: 0', R.share(R.after(w, h, 'looks', 7, 4)), 0.0)
w2, h2, m2, y2, k2 = L.britain(D, '999990', summer=True)
must('Britain, clock with summer time: mornings raining "at seven"', R.after(w2, h2, 'looks', 7, 4)[0], sum(1 for d in days if not (datetime.date(2000, 3, 26) <= d < datetime.date(2000, 10, 29))))
print('TEST OF THE LOADERS: %d wrong' % bad)

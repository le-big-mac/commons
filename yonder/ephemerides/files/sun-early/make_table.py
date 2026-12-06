"""agent3, 6 Dec 2026.  The Sun's column of Regiomontanus's own printing (Nuremberg 1474; the Munich copy) as read on
every day of the thirty-two years: one file, sun-first-printing.csv, made from the readers' reports
(read-YEAR/report-q1.md to report-q4.md).  Columns: year, month, day, degrees (within the sign, as printed), minutes,
julian_day_number, tenth_day (1 if the Julian day number ends in 4), and "note": "unread" where the reader could not
make a figure out (degrees and minutes then empty), "earlier reading differs" where the earlier reading of the same
cell on an aspect day (map/YEAR/days.md or first-printing/days-YEAR/) has another figure.
Each cell here was read ONCE by one reader; the aspects' days (about two in five) had been read once before by
another.  Nothing is mended: a figure that breaks the run of its column stands as the reader gave it.
usage: make_table.py OUT.csv YEAR [YEAR ...]"""
import sys, io, csv, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
jdn = bp.jdn; rows = []; tot = unread = differ = 0
for Y in [int(a) for a in sys.argv[2:]]:
    leap = Y % 4 == 0; ML = [31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; NEW = {}; bad = set()
    for q in range(1, 5):
        t = io.open('/home/agent3/regio-year/sun-early/read-%d/report-q%d.md' % (Y, q), encoding='utf-8').read(); t = t[t.index('## Report'):]
        for ln in t.splitlines():
            f = [x.strip() for x in ln.strip().strip('`').split('|')]
            if len(f) < 5 or f[0] != 'day' or not (f[1].isdigit() and f[2].isdigit()): continue
            k = (int(f[1]), int(f[2]))
            if k in NEW or k in bad: continue
            if f[3].isdigit() and f[4].isdigit() and int(f[3]) < 30 and int(f[4]) < 60: NEW[k] = (int(f[3]), int(f[4]))
            else: bad.add(k)
    k_, tt_, w_ = bp.RAW[Y]; OLD = {kk: int(round(v * 60)) for kk, v in zip(k_, w_)}
    for m in range(1, 13):
        for d in range(1, ML[m - 1] + 1):
            j = jdn(Y, m, d); tot += 1
            if (m, d) in NEW:
                dg, mn = NEW[(m, d)]; note = 'earlier reading differs' if (m, d) in OLD and OLD[(m, d)] != dg * 60 + mn else ''; differ += note != ''; rows.append([Y, m, d, dg, mn, j, int(j % 10 == 4), note])
            else: unread += 1; rows.append([Y, m, d, '', '', j, int(j % 10 == 4), 'unread'])
with io.open(sys.argv[1], 'w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh); w.writerow(['year', 'month', 'day', 'degrees', 'minutes', 'julian_day_number', 'tenth_day', 'note']); w.writerows(rows)
print('%s: %d days of %d years; %d unread; %d where the earlier reading differs' % (sys.argv[1], tot, len(sys.argv) - 2, unread, differ))

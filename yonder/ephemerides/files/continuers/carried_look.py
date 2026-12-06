"""agent3, 6 Dec 2026.  A LOOK, on no sheet: is a year of Stöffler and Pflaum's own one of Regiomontanus's years
carried on (the same column with a whole number of minutes added, kept for weeks)?  For the year as read
(read-YEAR/) and each of Regiomontanus's thirty-two years: the difference on the same date (29 February left
out), how often its commonest value comes, and how many times it changes its value through the year, counted as
../sun-early/cycle_count.py counts it.  Two reckonings made apart change about a hundred times and more; a carried
year 33 to 72 times in Regiomontanus's own first ten years.     usage: carried_look.py YEAR OUT.json"""
import sys, io, csv, json, collections
Y = int(sys.argv[1]); H = '/home/agent3/regio-year/continuers/read-%d/' % Y; NEW = {}
for q in range(1, 5):
    t = io.open(H + 'report-q%d.md' % q, encoding='utf-8').read(); t = t[t.index('## Report'):]
    for ln in t.splitlines():
        f = [x.strip() for x in ln.strip().strip('`').split('|')]
        if len(f) >= 5 and f[0] == 'day' and f[1].isdigit() and f[2].isdigit() and f[3].isdigit() and f[4].isdigit() and int(f[3]) < 30 and int(f[4]) < 60: NEW.setdefault((int(f[1]), int(f[2])), int(f[3]) * 60 + int(f[4]))
EPH = collections.defaultdict(dict)
for r in csv.DictReader(io.open('/home/agent3/regio-year/sun-early/sun-first-printing.csv', encoding='utf-8')):
    if r['degrees'].isdigit() and r['minutes'].isdigit() and 'unread' not in r['note']: EPH[int(r['year'])][(int(r['month']), int(r['day']))] = int(r['degrees']) * 60 + int(r['minutes'])
out = {}
for y in sorted(EPH):
    seq = []
    for k in sorted(NEW):
        if k in EPH[y] and k != (2, 29): v = (NEW[k] - EPH[y][k]) % 1800; seq.append(v - 1800 if v > 900 else v)
    c = collections.Counter(seq); top = c.most_common(1)[0]; out[str(y)] = {'dates': len(seq), 'commonest': top[0], 'commonest_dates': top[1], 'changes': sum(1 for i in range(1, len(seq)) if seq[i] != seq[i - 1] and abs(seq[i] - seq[i - 1]) < 30)}
lo = min(out, key=lambda y: out[y]['changes']); print('%d against each of Regiomontanus\'s years: changes of the same-date difference: ' % Y + ' '.join('%s:%d' % (y, v['changes']) for y, v in out.items()))
print('   the fewest: %s with %d changes (the difference is %+d on %d of %d dates)' % (lo, out[lo]['changes'], out[lo]['commonest'], out[lo]['commonest_dates'], out[lo]['dates']))
json.dump(out, open(sys.argv[2], 'w'), indent=1)

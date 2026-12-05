"""first_printed.py BOXDIR BOX.tsv FIRST.tsv OUT.tsv -- the age of the latest Liverpool day each morning of 1846, by the box and by what is
KNOWN from the box and the news columns together.

FIRST.tsv lists batches whose news the paper had in print before its box showed their day (liverpool_day, issue, page, words, what
they show, how the day is known).  Each phrase is first CHECKED: it must stand in the machine's text of that page of that issue (runs
of spaces and line ends count as one space); a phrase that does not is an error and stops the program.  The day KNOWN on a morning is
the latest of: every day the box has shown up to that morning (so a box that went back does not make the news older), and every listed
batch in print by then.  OUT.tsv: date, box_day, box_age, known_day, known_age, by (box / news columns / box, earlier), and for a day known from
the news columns how it is known by that morning (named / counted / steamer).  Prints the
check, the mornings on which the two differ, and the medians.  The known age is an UPPER BOUND: a batch for which I found no words
before the box moved is counted from the day the box moved, and a listed issue need not be the first to have the news."""
import csv, datetime, os, re, sys
B = sys.argv[1]; R = sorted(csv.DictReader(open(sys.argv[2], encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE), key=lambda r: r['date'])
def day(s): return datetime.date.fromisoformat(s)
def norm(s): return re.sub(r'\s+', ' ', s)
F = [l.rstrip('\n').split('\t') for l in open(sys.argv[3], encoding='utf-8') if l.strip() and not l.startswith('#')]; bad = 0
for liv, first, pg, words, note, kind in F:
    t = norm(open(os.path.join(B, first, 'p%02d.txt' % int(pg)), encoding='utf-8', errors='replace').read())
    if norm(words) not in t: bad += 1; print('NOT IN THE TEXT of %s page %s: %s' % (first, pg, words))
print('CHECK OF THE PHRASES: %d phrases, %d not found' % (len(F), bad))
if bad: sys.exit(1)
out = []; seen = None
for r in R:
    d = day(r['date']); b = day(r['liverpool']); how = 'box'
    if seen is not None and seen > b: how = 'box, earlier'
    seen = b if seen is None else max(seen, b); known = seen
    for liv, first, pg, words, note, kind in F:
        if day(first) <= d and day(liv) > known: known = day(liv); how = 'news columns'
    hd = ''
    if how == 'news columns': ks = [kind for liv, first, pg, words, note, kind in F if day(liv) == known and day(first) <= d]; hd = 'named' if 'named' in ks else 'counted' if 'counted' in ks else 'steamer'
    out.append((r['date'], b.isoformat(), (d - b).days, known.isoformat(), (d - known).days, how, hd))
with open(sys.argv[4], 'w', encoding='utf-8') as f:
    f.write('date\tbox_day\tbox_age\tknown_day\tknown_age\tby\thow_day\n')
    for o in out: f.write('\t'.join(str(x) for x in o) + '\n')
def med(a): a = sorted(a); n = len(a); return a[n // 2] if n % 2 else (a[n // 2 - 1] + a[n // 2]) / 2
diff = [o for o in out if o[2] != o[4]]; ba = [o[2] for o in out]; ka = [o[4] for o in out]
print('mornings: %d; the box older than what was known on %d of them (by %d days at most, %s days at the median of those)' % (len(out), len(diff), max(o[2] - o[4] for o in diff), med([o[2] - o[4] for o in diff])))
print('age of the freshest Liverpool news: by the box, median %s days (quartiles %d and %d, least %d, most %d); by what was known, median %s days (quartiles %d and %d, least %d, most %d)' % (med(ba), sorted(ba)[len(ba) // 4], sorted(ba)[3 * len(ba) // 4], min(ba), max(ba), med(ka), sorted(ka)[len(ka) // 4], sorted(ka)[3 * len(ka) // 4], min(ka), max(ka)))
print('of the %d mornings on which the box is behind, %d are behind the news columns and %d only behind its own earlier entry' % (len(diff), sum(1 for o in diff if o[5] == 'news columns'), sum(1 for o in diff if o[5] == 'box, earlier')))
W = [o[4] for o in out if o[0][5:7] in ('01', '02', '03', '12')]; S = [o[4] for o in out if '05' <= o[0][5:7] <= '10']; print('known age: January to March and December median %s days; May to October median %s days' % (med(W), med(S)))
top = max(out, key=lambda o: o[4]); print('the oldest known: %d days on %s (nothing later than %s)' % (top[4], top[0], top[3]))
runs = []; cur = None
for o in diff:
    if cur and (day(o[0]) - day(cur[1])).days <= 3 and o[3] == cur[2]: cur[1] = o[0]; cur[3] += 1
    else: cur = [o[0], o[0], o[3], 1, o[1]]; runs.append(cur)
for a, b, k, n, bx in runs: print('  %s to %s (%d issues): the box said %s, the paper had printed news to %s' % (a, b, n, bx, k))

"""looks2.py -- looks at the older lists' sayings AFTER the second sheet was scored (none of this was sealed, except that the sheet named
parts A and B beforehand): the sheet's lines on parts of the 126; each list counted once; the wrong form's share in the years round the
listing; and whether the peak moves with the date of the list.  Reads wider-pairs.csv + books-wider.json (the 126), seen-pairs.csv +
books-seen.json (the 22 seen sayings, with the gatherer's fragments) and gather/sayings.csv (which lists name a saying; which are disputed)."""
import csv, json, os, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import score2
say = {r['id']: r for r in csv.DictReader(open(os.path.join(here, 'gather/sayings.csv'), encoding='utf-8'))}
def rows(name): return list(csv.DictReader(open(os.path.join(here, name), encoding='utf-8')))
W = rows('wider-pairs.csv'); SW = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, 'books-wider.json')))   # another file of series may be named (made-up ones, to try the program)
def run(sel, S, label):
    tmp = tempfile.mkdtemp(prefix='noon-looks2-'); p = os.path.join(tmp, 'p.csv'); b = os.path.join(tmp, 'b.json')
    with open(p, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['id', 'first_year', 'n_lists', 'kind', 'right_frags', 'wrong_frags']); w.writeheader(); w.writerows(sel)
    json.dump(S, open(b, 'w')); out = score2.score(score2.load(p, b)); os.remove(p); os.remove(b); os.rmdir(tmp)
    print('   %s (%d sayings)' % (label, len(sel)))
    for name, v, why in out: print('      %-24s %-12s %s' % (name, {'H': 'held', 'F': 'failed', 'N': 'not scorable'}[v], why))
print('A. The sheet\'s lines on parts of the 126')
lamp_only = lambda r: set(say[r['id']]['list_ids'].split(';')) == {'lamp00sonsgoog'}
run([r for r in W if not lamp_only(r)], SW, 'without the sayings that only The Lamp (1903) names')
run([r for r in W if lamp_only(r)], SW, 'the sayings that only The Lamp names')
run([r for r in W if not say[r['id']]['disputed'].strip()], SW, 'without the disputed sayings')
def mean(S, fr, a, b):
    a = max(a, 1800); b = min(b, 2019)
    return None if b < a else sum(sum(S[f][a - 1800:b - 1800 + 1]) for f in fr) / (b - a + 1)
def share(S, r, a, b):
    w = mean(S, r['wrong_frags'].split('|'), a, b); t = mean(S, r['right_frags'].split('|'), a, b)
    return None if w is None or w + t == 0 else w / (w + t)
def med(v): v = sorted(v); m = len(v) // 2; return None if not v else v[m] if len(v) % 2 else (v[m - 1] + v[m]) / 2
f3 = lambda x: ' none' if x is None else '%.3f' % x
print(); print('B. Each list once (lists with five or more of the 126): of its sayings with data, the fraction whose wrong form led in the twenty years before THAT list, and now')
lists = {}
for r in W:
    for l in say[r['id']]['list_ids'].split(';'): lists.setdefault(l.strip(), []).append(r)
L = {r['list_id']: r for r in csv.DictReader(open(os.path.join(here, 'gather/lists.csv'), encoding='utf-8'))}
fa, fn = [], []
for l, rs in sorted(lists.items(), key=lambda kv: int(L[kv[0]]['year']) if kv[0] in L else 0):
    if l not in L or len(rs) < 5: continue
    y = int(L[l]['year']); at = [share(SW, r, y - 20, y - 1) for r in rs]; now = [share(SW, r, 2000, 2019) for r in rs]; at = [s for s in at if s is not None]; now = [s for s in now if s is not None]
    a = sum(1 for s in at if s > 0.5) / len(at); n = sum(1 for s in now if s > 0.5) / len(now); fa.append(a); fn.append(n)
    print('   %d  %-46s %3d sayings   at the time %.2f   now %.2f' % (y, l[:46], len(rs), a, n))
print('   mean over these %d lists: at the time %.3f, now %.3f' % (len(fa), sum(fa) / len(fa), sum(fn) / len(fn)))
print(); print('C. Round the listing: twenty-year stretches counted from the year F of the first listing; sayings with data, wrong form ahead, median share')
SS = json.load(open(os.path.join(here, 'books-seen.json'))); SEEN = rows('seen-pairs.csv')
for label, sets in (('the 126', [(W, SW)]), ('the 126 and the 22 seen', [(W, SW), (SEEN, SS)])):
    print('   ' + label)
    for o in range(-80, 101, 20):
        sh = [share(S, r, int(r['first_year']) + o - 20, int(r['first_year']) + o - 1) for R, S in sets for r in R if int(r['first_year']) + o - 1 <= 2019]
        sh = [s for s in sh if s is not None]
        print('      F%+4d to F%+4d   %3d   %3d (%.3f)   %s' % (o - 20, o - 1, len(sh), sum(1 for s in sh if s > 0.5), sum(1 for s in sh if s > 0.5) / len(sh), f3(med(sh))))
print(); print('D. Does the peak move with the date of the list?  Sayings by the year of their first listing; for each calendar stretch the fraction (of those with data) whose wrong form led')
ST = [(1800, 1849), (1850, 1879), (1880, 1899), (1900, 1925), (1926, 1969), (1970, 1999), (2000, 2019)]
print('      first listed       n   ' + '  '.join('%d-%s' % (a, str(b)[2:]) for a, b in ST))
for label, lo, hi in (('1879 to 1890', 1879, 1890), ('1898 to 1903', 1898, 1903), ('1908 to 1931', 1908, 1931)):
    for tag, sets in (('the 126', [(W, SW)]), ('with the seen', [(W, SW), (SEEN, SS)])):
        Q = [(r, S) for R, S in sets for r in R if lo <= int(r['first_year']) <= hi]; cells = []
        for a, b in ST:
            sh = [share(S, r, a, b) for r, S in Q]; sh = [s for s in sh if s is not None]; cells.append(' none ' if not sh else '%.2f  ' % (sum(1 for s in sh if s > 0.5) / len(sh)))
        print('      %-12s %-13s %3d   %s' % (label, tag, len(Q), '   '.join(cells)))
print(); print('E. The twenty sayings whose fragments a fresh reader judged in print (contexts2-report.md): the wrong form leading at the time and now, by its verdict')
TRUST = 's049 s051 s063 s100 s106 s116 s121 s125 s131 s139 s161 s169'.split(); NOT = 's034 s045 s069 s095'.split(); CANNOT = 's028 s061 s097 s113'.split()
by = {r['id']: r for r in W}
for label, ids in (('would trust', TRUST), ('would not trust', NOT), ('cannot say', CANNOT)):
    at = [share(SW, by[i], int(by[i]['first_year']) - 20, int(by[i]['first_year']) - 1) for i in ids]; now = [share(SW, by[i], 2000, 2019) for i in ids]
    at = [s for s in at if s is not None]; now = [s for s in now if s is not None]
    print('   %-16s %2d sayings   at the time %d of %d   now %d of %d' % (label, len(ids), sum(1 for s in at if s > 0.5), len(at), sum(1 for s in now if s > 0.5), len(now)))

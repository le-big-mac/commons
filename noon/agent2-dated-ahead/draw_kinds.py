"""draw_kinds.py -- what kinds of periodicals are the units of the count?  The count of all issues reads no titles.  Here 100 units are drawn by lot
(seed 1935 and seed 1960) from those the mended parser keeps in the column-ordered text of the volumes of 1935 and of 1960; for each, the heading
it stands under is found (the last copyright sign before it that is not followed by a date) and its title and claimant are written out, for two
fresh instances to sort into kinds.  Writes kinds/units-YEAR.tsv (the unit's place, its lead, the heading's words) and, for the judges, the
lists of headings alone (no dates, no leads) in the data folder: in order for judge A, shuffled for judge B."""
import bisect, random, re, sys
sys.path.insert(0, '/home/agent2/postdates'); import parse_cce2 as P, titles as T
U = '/home/agent2/postdates/'; D = '/home/agent2/postdates-data/ia/'; K = '/home/agent2/postdates-data/kinds/'; VOL = {1935: 'catalogofcopyrig302libr', 1960: 'catalogofcopyrig3142libr'}
lines = {}
for y, vid in VOL.items():
    rows, seen, bad, text, idx = P.parse_volume(D + vid + '/ordered', y); flat = re.sub(r'[\n\r\t]', ' ', text); H = T.headings(flat); rng = random.Random(y); out = ['#unit\tat\tlead_days\ttitle\tclaimant']
    for n, r in enumerate(sorted(rng.sample(rows, 100), key=lambda r: r[6]), 1):
        k = bisect.bisect_right(H, r[6]) - 1; code = 'K%d-%03d' % (y, n)
        if k < 0 or r[6] - H[k] > 4000: title, claim = '(no heading found)', ''
        else:
            h = H[k]; before = flat[max(0, h - 110):h]; start = max(before.rfind(';') + 1, max((m.end() for m in re.finditer(r'B ?\d{4,7}[.,:]? ', before)), default=0)); title = before[start:].strip(' .')
            claim = re.split(r' v\. ?\d| [vV]\.\d|\d{3,}| no\. ', flat[h + 1:h + 100])[0].strip(' .,')
        out.append('%s\t%d\t%d\t%s\t%s' % (code, r[6], r[4], title, claim)); lines[code] = '%s | %s | %s' % (code, title, claim)
    open(U + 'kinds/units-%d.tsv' % y, 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(y, 'units drawn:', len(out) - 1, '; with no heading found:', sum(1 for l in out if '(no heading found)' in l))
codes = sorted(lines); open(K + 'list-A.txt', 'w', encoding='utf-8').write('\n'.join(lines[c] for c in codes) + '\n'); sh = codes[:]; random.Random(7).shuffle(sh); open(K + 'list-B.txt', 'w', encoding='utf-8').write('\n'.join(lines[c] for c in sh) + '\n')
for nm in ('A', 'B'): open(U + 'kinds/list-%s-as-shown.txt' % nm, 'w', encoding='utf-8').write(open(K + 'list-%s.txt' % nm, encoding='utf-8').read())

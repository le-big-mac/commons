"""plan2.py CANDIDATES.csv ITEMSROOT TABLES.csv PLAN.csv -- the second sheet's plan: for every candidate whose OCR is on disk, is there a table of
numbers (findtable2.py: the longest chain that is a table of logarithms by its own text), and which
PICTURES are to be fetched.  What is new against plan.py, after the first sheet's faults:
  * the pictures of a scan may be numbered from 1 where the OCR's index counts from 0 (ITEMSROOT/ITEM/shift.txt, written by leaf0.py): the leaf
    written to PLAN.csv is the PICTURE's number, the OCR's leaf plus the shift;
  * 'before': sixteen leaves at most (first-k, first-2k, ...), not below picture 5;
  * 'after': last+k, last+2k, ... as far as last+T (every sampled leaf, not every second), not beyond the book's last leaf but two;
  * a chain of something else ('other') is listed in TABLES.csv and not fetched.
The sampling of the table itself is as before: T = its leaves, k = max(1, round(T / 60)), first, first+k, ... up to last, inside a run.
TABLES.csv: identifier, pilot, found, step, first, last, hits, runs, m_first, m_last, book_leaves, k, kind, share, catch, shift.
PLAN.csv: identifier, leaf (the picture's), role, argument."""
import csv, gzip, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import findtable as F, findtable2 as F2
cand, root, tout, pout = sys.argv[1:5]; nt = npl = 0
def shift(it):
    p = os.path.join(root, it, 'shift.txt')
    return int(open(p).read().split()[0]) if os.path.exists(p) and open(p).read().split()[0] in ('0', '1') else None
with open(tout, 'w', newline='') as ft, open(pout, 'w', newline='') as fp:
    wt, wp = csv.writer(ft), csv.writer(fp)
    wt.writerow(['identifier', 'pilot', 'found', 'step', 'first', 'last', 'hits', 'runs', 'm_first', 'm_last', 'book_leaves', 'k', 'kind', 'share', 'catch', 'shift']); wp.writerow(['identifier', 'leaf', 'role', 'argument'])
    for r in csv.DictReader(open(cand, encoding='utf-8')):
        it = r['identifier']; d = os.path.join(root, it)
        if not (os.path.exists(os.path.join(d, 'hocr_pageindex.json.gz')) and os.path.exists(os.path.join(d, 'hocr_searchtext.txt.gz'))): wt.writerow([it, '', 'no-ocr'] + [''] * 13); continue
        try: t = F2.find2(d, minhits=12)
        except Exception as e: wt.writerow([it, '', 'error'] + [''] * 13); continue
        nleaves = len(json.load(gzip.open(os.path.join(d, 'hocr_pageindex.json.gz'), 'rt')))
        if not t: wt.writerow([it, '', 'none'] + [''] * 7 + [nleaves] + [''] * 5); continue
        a, b = t['leaves']; T = b - a + 1; k = max(1, round(T / 60)); kd, sl, ct = t['kind'], t['share'], t['catch']; sh = shift(it)
        arg = {i: m + ct * t['step'] for i, m in F.arguments(t).items() if m + ct * t['step'] >= 100000}          # a chain that caught the page's last number is moved down a step
        wt.writerow([it, '', 'table', t['step'], a, b, t['hits'], ';'.join('%d:%d-%d:%d' % tuple(x) for x in t['runs']), t['m_first'], t['m_last'], nleaves, k, kd, '%.2f' % sl, ct, '' if sh is None else sh])
        if kd == 'other' or sh is None: continue                         # not fetched: a chain of something else, or a scan whose numbering is not yet known
        nt += 1
        for leaf in range(a, b + 1, k):
            if leaf in arg: wp.writerow([it, leaf + sh, 'table', arg[leaf]]); npl += 1
        for j in range(1, 17):
            if a - k * j + sh >= 5: wp.writerow([it, a - k * j + sh, 'before', '']); npl += 1
        j = 1
        while k * j <= T and b + k * j <= nleaves - 3:
            wp.writerow([it, b + k * j + sh, 'after', max(100000, round(t['m_first'] + ct * t['step'] + (k * j) / T * (t['m_last'] - t['m_first'])))]); npl += 1; j += 1
print(nt, 'tables to fetch;', npl, 'pictures planned')

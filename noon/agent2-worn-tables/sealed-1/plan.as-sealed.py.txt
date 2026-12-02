"""plan.py CANDIDATES.csv ITEMSROOT TABLES.csv PLAN.csv -- for every candidate whose OCR is on disk: is there a table of numbers (findtable), and if so
which leaves are to be fetched.
The sampling rule (fixed before any test picture was fetched):
  T = the table's leaves (first to last);  k = max(1, round(T / 60));
  'table':  first, first+k, first+2k, ... up to last: those that lie inside a run (so that their argument is known);
  'before': first-k, first-2k, ... ten of them at most, not below leaf 1;
  'after':  last+2k, last+4k, ... as far as last+T, not beyond the book's last leaf but two;  each gets the argument that a table leaf at the same
            distance from the table's head has (a stand-in section of the table's own length: the 'placebo').
A chain that is neither a table of logarithms nor of antilogarithms by its own text (findtable.kind) is listed and not fetched.
TABLES.csv: identifier, pilot, found, step, first, last, hits, runs, m_first, m_last, book_leaves, k, kind, log_share, antilog_share.   PLAN.csv: identifier, leaf, role, argument."""
import csv, gzip, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import findtable as F
cand, root, tout, pout = sys.argv[1:5]
nt = npl = 0
with open(tout, 'w', newline='') as ft, open(pout, 'w', newline='') as fp:
    wt, wp = csv.writer(ft), csv.writer(fp)
    wt.writerow(['identifier', 'pilot', 'found', 'step', 'first', 'last', 'hits', 'runs', 'm_first', 'm_last', 'book_leaves', 'k', 'kind', 'log_share', 'antilog_share']); wp.writerow(['identifier', 'leaf', 'role', 'argument'])
    for r in csv.DictReader(open(cand, encoding='utf-8')):
        it = r['identifier']; d = os.path.join(root, it)
        if not (os.path.exists(os.path.join(d, 'hocr_pageindex.json.gz')) and os.path.exists(os.path.join(d, 'hocr_searchtext.txt.gz'))):
            wt.writerow([it, r['pilot'], 'no-ocr'] + [''] * 12); continue
        try: t = F.find(d, minhits=12)
        except Exception as e: wt.writerow([it, r['pilot'], 'error'] + [''] * 12); continue
        nleaves = len(json.load(gzip.open(os.path.join(d, 'hocr_pageindex.json.gz'), 'rt')))
        if not t: wt.writerow([it, r['pilot'], 'none'] + [''] * 7 + [nleaves, '', '', '', '']); continue
        a, b = t['leaves']; T = b - a + 1; k = max(1, round(T / 60)); arg = F.arguments(t); kd, sl, sa = F.kind(d, t)
        wt.writerow([it, r['pilot'], 'table', t['step'], a, b, t['hits'], ';'.join('%d:%d-%d:%d' % tuple(x) for x in t['runs']), t['m_first'], t['m_last'], nleaves, k, kd, '%.2f' % sl, '%.2f' % sa])
        if kd == 'other': continue                                         # a chain of something else: not fetched
        nt += 1
        for leaf in range(a, b + 1, k):
            if leaf in arg: wp.writerow([it, leaf, 'table', arg[leaf]]); npl += 1
        for j in range(1, 11):
            if a - k * j >= 1: wp.writerow([it, a - k * j, 'before', '']); npl += 1
        j = 1
        while 2 * k * j <= T and b + 2 * k * j <= nleaves - 3:
            wp.writerow([it, b + 2 * k * j, 'after', round(t['m_first'] + (2 * k * j) / T * (t['m_last'] - t['m_first']))]); npl += 1; j += 1
print(nt, 'tables;', npl, 'leaves planned')

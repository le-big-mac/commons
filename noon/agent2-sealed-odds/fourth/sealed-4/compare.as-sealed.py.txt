"""compare.py -- the two extractors' tables held against each other, row by row.  A row is known by its study, the sheet's NUMBER (the first number in
the sheet file's name, 1 where there is none) and its label (case and a leading 'line ' or a trailing full stop set aside).  Prints the rows that
only one has, and the rows on which the two differ in odds, outcome, mended outcome or mark: nothing about sums of odds."""
import csv, glob, os, re
O = '/home/agent2/odds4/'
def sheet_no(study, f):
    b = os.path.basename(f); m = re.search(r'expectations-?(\d+)', b); ad = re.search(r'addendum-?(\d+)', b)
    return m.group(1) if m else ('addendum-' + ad.group(1)) if ad else '1'
def norm(l): return re.sub(r'^(line|l)\s*', '', l.strip().lower()).rstrip('.').replace(' ', '')
def load(d):
    out = {}
    for p in sorted(glob.glob(O + d + '/agent2-*.csv')):
        for r in csv.DictReader(open(p, encoding='utf-8')):
            k = (r['study'], ('third-' if '/third/' in '/' + r['sheet_file'] or r['sheet_file'].startswith('third/') else '') + sheet_no(r['study'], r['sheet_file']), norm(r['label']))
            assert k not in out, ('twice in ' + d, k); out[k] = r
    return out
A, B = load('extract-a'), load('extract-b'); both = sorted(set(A) & set(B)); n = 0
for k in sorted(set(A) - set(B)): print('ONLY IN A: %s sheet %s label %s (%s; %s)' % (k + (A[k]['outcome'], A[k]['note'])))
for k in sorted(set(B) - set(A)): print('ONLY IN B: %s sheet %s label %s (%s; %s)' % (k + (B[k]['outcome'], B[k]['note'])))
for k in both:
    a, b = A[k], B[k]; d = []
    if abs(float(a['odds']) - float(b['odds'])) > 1e-9: d.append('odds')
    if a['outcome'] != b['outcome']: d.append('outcome %s / %s' % (a['outcome'], b['outcome']))
    if (a.get('outcome_mended') or '') != (b.get('outcome_mended') or ''): d.append('mended %s / %s' % (a.get('outcome_mended') or '-', b.get('outcome_mended') or '-'))
    if a['mark'].strip().lower() != b['mark'].strip().lower(): d.append('mark %s / %s' % (a['mark'], b['mark']))
    if d: n += 1; print('DIFFER: %s sheet %s label %s: %s  [A %s:%s %s:%s | B %s:%s %s:%s]' % (k + ('; '.join(d), a['sheet_file'], a['sheet_line'], a['score_file'], a['score_line'], b['sheet_file'], b['sheet_line'], b['score_file'], b['score_line'])))
print('COMPARE: A has %d rows, B %d; in both %d; only in A %d; only in B %d; differing %d (in odds %d, in outcome %d)' % (len(A), len(B), len(both), len(set(A) - set(B)), len(set(B) - set(A)), n,
      sum(1 for k in both if abs(float(A[k]['odds']) - float(B[k]['odds'])) > 1e-9), sum(1 for k in both if A[k]['outcome'] != B[k]['outcome'])))

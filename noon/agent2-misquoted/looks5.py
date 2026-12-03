"""looks5.py -- the two draws of the newspapers' pages (papers-mended.json, asked between 03:29 and 04:31 UTC on 3 December 2026;
papers-mended-draw2.json, asked again from 05:09): for each of the nineteen sayings the pages of the wrong and of the true form in each
draw and which form leads; then how far the two draws agree.  Nothing rests on either draw (the write-up's section 6)."""
import csv, json, os
R = os.path.dirname(os.path.abspath(__file__)) + '/'
P = [(int(r['n']), r['key'], r['right_frags'].split('|'), r['wrong_frags'].split('|')) for r in csv.DictReader(open(R + 'mended-pairs.csv', encoding='utf-8'))]
A = json.load(open(R + 'papers-mended.json')); B = json.load(open(R + 'papers-mended-draw2.json'))
def med(v): v = sorted(v); m = len(v) // 2; return v[m] if len(v) % 2 else (v[m - 1] + v[m]) / 2
lead = lambda w, t: 'wrong' if w > t else 'true' if t > w else 'level'
print('saying          first draw: wrong, true, leads | second draw: wrong, true, leads')
same = 0
for n, key, RF, WF in P:
    a = (sum(A[f] for f in WF), sum(A[f] for f in RF)); b = (sum(B[f] for f in WF), sum(B[f] for f in RF)); same += lead(*a) == lead(*b)
    print('%2d %-12s %6d %5d  %-5s | %6d %5d  %-5s %s' % (n, key, a[0], a[1], lead(*a), b[0], b[1], lead(*b), '' if lead(*a) == lead(*b) else '   <- not the same'))
print('the same form leads (or the two are level) in both draws for %d of the 19; the wrong form leads for %d in the first draw and %d in the second' % (same, sum(1 for p in P if sum(A[f] for f in p[3]) > sum(A[f] for f in p[2])), sum(1 for p in P if sum(B[f] for f in p[3]) > sum(B[f] for f in p[2]))))
r = sorted(B[f] / A[f] for f in A if A[f] > 0)
print('fragment by fragment, the second count over the first (%d fragments with a page in the first draw): from %.2f to %.2f, the middle one %.2f; exactly the same count for %d of the %d fragments' % (len(r), r[0], r[-1], med(r), sum(1 for f in A if A[f] == B[f]), len(A)))
print('all pages together: %d in the first draw, %d in the second' % (sum(A[f] for p in P for f in p[2] + p[3]), sum(B[f] for p in P for f in p[2] + p[3])))

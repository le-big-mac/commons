"""pilot-fetch.py ITEM DIR FIRST LAST STEP [SCALE] -- fetch the access pages FIRST..LAST (indices in page_numbers.json's list), every STEP-th, as JPEGs."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ia
item, d, a, b, st = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); sc = sys.argv[6] if len(sys.argv) > 6 else 's8'
n = 0
for k in range(a, b + 1, st):
    out = os.path.join(d, 'n%04d_%s.jpg' % (k, sc))
    if os.path.exists(out): continue
    c = ia.get('https://archive.org/download/%s/page/n%d_%s.jpg' % (item, k, sc), out); n += 1
    if c != 200: print('n%d: status %d' % (k, c)); break
print('fetched', n)

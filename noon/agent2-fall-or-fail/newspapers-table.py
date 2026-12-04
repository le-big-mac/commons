"""newspapers-table.py -- twelve newspaper pages from the Library of Congress (found by loc-before.py and loc-spring65.py), in order of their days,
with what a blind reader copied from the strip of each (eye/reader-newspapers.md).  The key that says which strip is which page is in my private
folder; the pages are named here by paper, day and page."""
import json, re
K = json.load(open('/home/agent2/fall-data/strips-loc.json', encoding='utf-8'))
R = dict((a, [x.strip() for x in b.split('|')]) for a, b in re.findall(r'^(h\d\d):\s*(.+?)\s*$', open('/home/agent2/fall/eye/reader-newspapers.md', encoding='utf-8').read(), re.M)); assert len(R) == 12
MON = dict(January=1, February=2, March=3, April=4, May=5, June=6, July=7, August=8, September=9, October=10, November=11, December=12)
def day(w): m = re.search(r'(\d+) (\w+) (18\d\d)', w); return (int(m.group(3)), MON[m.group(2)], int(m.group(1)))
print('NEWSPAPERS: the reader\'s copy: between "that we" and "in" | after "the support of" | after "The"   --   the page')
for n, v in sorted(K.items(), key=lambda kv: day(kv[1]['what'])): print('  %-21s | %-36s | %-11s  --  %s  [%s]' % (tuple(R[n]) + (v['what'], n)))
w = lambda n: re.sub(r'\(.*', '', R[n][0]).split()[-1]
pre = [n for n, v in K.items() if day(v['what']) < (1865, 1, 1)]; may = [n for n, v in K.items() if day(v['what']) >= (1865, 1, 1)]
print('Of the %d pages before 1865 the reader finds "fall" on %d (sure of %d); of the %d of May 1865, "fail" on %d (sure of %d).' % (len(pre), sum(1 for n in pre if w(n) == 'fall'), sum(1 for n in pre if w(n) == 'fall' and '(sure)' in R[n][0]), len(may), sum(1 for n in may if w(n) == 'fail'), sum(1 for n in may if w(n) == 'fail' and '(sure)' in R[n][0])))

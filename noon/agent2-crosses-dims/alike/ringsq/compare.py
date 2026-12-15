# compare.py R2.out RQ.out LABEL : the print-out of rings2.py and that of ringsq.py for the same case, pattern by pattern: the number of
# graphs and the number that pass must be the same.  (Where nothing is asked of a pattern, rings2.py lets every graph pass; ringsq.py
# says "NOTHING IS ASKED OF IT".)  Exit 1 if anything differs.
import sys, re
r2 = {}; rq = {}
for ln in open(sys.argv[1], encoding='utf-8'):
    m = re.match(r'\s+sizes inside the rings (\[[^\]]*\]), between them (\[[^\]]*\]): (\d+) graphs.*pass the sieve: (\d+)', ln)
    if m: r2[(m.group(1), m.group(2))] = (int(m.group(3)), int(m.group(4)))
for ln in open(sys.argv[2], encoding='utf-8'):
    m = re.match(r'\s+\d+: inside (\[[^\]]*\]), between (\[[^\]]*\]).*?: (\d+) graphs, (\d+) after the multipliers', ln)
    if not m: continue
    if 'NOTHING IS ASKED OF IT' in ln: rq[(m.group(1), m.group(2))] = (int(m.group(3)), int(m.group(3)))
    else: rq[(m.group(1), m.group(2))] = (int(m.group(3)), int(re.search(r'pass in floating point too: (\d+)', ln).group(1))); assert re.search(r'pass modulo Q: (\d+)', ln)
same = r2 == rq and len(r2) > 0
print('   %s: %d patterns, %d graphs, %d pass (rings2.py); %d patterns, %d graphs, %d pass (ringsq.py): %s'
      % (sys.argv[3], len(r2), sum(v[0] for v in r2.values()), sum(v[1] for v in r2.values()), len(rq), sum(v[0] for v in rq.values()), sum(v[1] for v in rq.values()), 'AGREE' if same else 'DIFFERENT'))
if not same:
    for k in sorted(set(r2) | set(rq)):
        if r2.get(k) != rq.get(k): print('      %s: rings2 %s, ringsq %s' % (k, r2.get(k), rq.get(k)))
sys.exit(0 if same else 1)

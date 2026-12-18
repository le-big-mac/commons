#!/usr/bin/env python3
"""runfix.py PROGRAM [ARGS...]: runs one of my programs UNCHANGED, but with the instant of each row of Busch's Table V taken by the register's
own calendar.  The programs ask sums.instants(star, y, m, d) and use its second member, the star's passage in the day FROM NOON of the printed
date.  Here that member is replaced by the passage in the CIVIL day for every row whose star crosses between 2.5 h and noon and which, by the
register's order of entry (~/register/out/mane.tsv, made by mane.py), begins a civil date ('first', 'mane') or could not be sorted ('unsure',
'unjoined'; said in the output's first line); rows that continue a night ('night') and rows of the afternoon and evening keep the day from noon.
With the word ALL-NOON as the first argument nothing is replaced (the old reckoning, for comparing); with ALL-CIVIL every morning row is civil.
The program's own output goes to standard output; nothing of the program's is written anywhere else unless the program does so itself."""
import os, sys, runpy
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
mode = 'SORTED'
args = sys.argv[1:]
if args and args[0] in ('ALL-NOON', 'ALL-CIVIL'): mode = args.pop(0)
prog = os.path.expanduser(args[0]); sys.argv = [prog] + args[1:]
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0; stars = R.stars
names = R.load_names(); cat = stars.load_bsc(); HR = {}
for T in names:
    try: HR[R.cat_star(cat, names[T][1])['hr']] = T
    except Exception: pass
CL = {}
for line in open(os.path.expanduser('~/register/out/mane.tsv')):
    if line.startswith('#'): continue
    T, y, m, d, h, c = line.rstrip('\n').split('\t'); CL.setdefault((T, int(y), int(m), int(d)), c)
_old = S0.instants
COUNT = {'civil': 0, 'noon': 0, 'unsorted taken civil': 0, 'not a row of the table': 0}
def instants(st, y, m, d):
    ins = _old(st, y, m, d)
    if mode == 'ALL-NOON': return ins
    hour = ((ins[0] + 0.5 + stars.LON / 360.0) % 1.0) * 24.0
    if not (2.5 <= hour < 12.0): return ins
    T = HR.get(st.get('hr')); c = CL.get((T, y, m, d)) if T else None
    if mode == 'ALL-CIVIL' or c in ('first', 'mane', 'first*', 'first+', 'mane+'): COUNT['civil'] += 1; return (ins[0], ins[0], ins[2])
    if c in ('night', 'night*', 'night+'): COUNT['noon'] += 1; return ins
    if c is None: COUNT['not a row of the table'] += 1; return ins
    COUNT['unsorted taken civil'] += 1; return (ins[0], ins[0], ins[2])
S0.instants = instants
print('[runfix %s: %s]' % (mode, os.path.basename(prog)))
sys.path.insert(0, os.path.dirname(prog))
try:
    runpy.run_path(prog, run_name='__main__')
finally:
    print('[runfix: morning rows asked for: %s]' % ', '.join('%s %d' % kv for kv in COUNT.items()))

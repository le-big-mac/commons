"""patch-rings-23.py [write] : 102 POINTS, the programs' part (the words follow in patch-rings-24.py).
Found on the evening of 14 December 2026 and read by the paper's referee at its twentieth look the same night: a graph on 102 points with
five neighbours and all points alike cannot be packed in three layers.  Connected, it is made of six rings of 17 points; 17 divides neither
number of centres (15, 12, 15), so every one of the three numbers that three layers need must be an eigenvalue of the table B_1; and no
graph of six rings of 17 has them.  The search is a new program, in C and in exact arithmetic modulo a prime (ringsq.c with its driver
ringsq.py), written and run in a working folder at home (~/crosses-102).  This patch
  (1) copies the programs and their print-outs into alike/ringsq/, byte for byte but for the working folder's name in ten scripts, which
      becomes the new place's (so that the summaries can be made again here); NOT copied: the compiled program, the C program's inputs
      (88 MB of numbers), the raw outputs of the comparisons;
  (2) gives alike/small-cases.py a kind for 102 points that reads the summary of the run through all patterns;
  (3) has finish.sh compile the C program, run its control and make the two summaries again from the parts, and make the table up to 109;
  (4) puts the new files into the list of publish-crosses.py.
It refuses to write unless the print-outs say what the words will say.  All patterns are asserted first; files are written at the end,
and only with "write".  After it: alike/small-cases.py 109 and 120 into their print-outs."""
import sys, re, os, glob, shutil
D = '/home/agent2/crosses-dims/'; W = '/home/agent2/crosses-102/'; NEW = D + 'alike/ringsq/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
rd = lambda f: open(W + f, encoding='utf-8').read()
# ---- what the print-outs must say
b = rd('fullb-6-17-5-3.out'); assert 'patterns of sizes that join the rings: 639, all looked at; every graph asked for all three numbers' in b and 'pass modulo Q: 0; of these pass in floating point too: 0; with a packing: 0; none: 0; not decided: 0' in b
a = rd('full-6-17-5-3.out'); assert 'ruled out by the ring sums: 549; kept: 90' in a and 'pass modulo Q: 0; of these pass in floating point too: 0; with a packing: 0; none: 0; not decided: 0' in a
for f in ('compare-1.out', 'compare-2.out', 'compare-3.out'): assert rd(f).strip().endswith('ALL AGREE'), f
assert rd('old-cases.out').strip().endswith('ALL RAN'); assert 'pass modulo Q: 2; pass in floating point too: 2; with a packing: 2; none: 0; not decided: 0' in rd('control-4-7-3-3.out').strip().split('\n')[-1]
# ---- (1) the files
SCRIPTS = ['ringsq.c', 'ringsq.py', 'packing.py', 'patterns.py', 'compare.py', 'compare-1.sh', 'compare-2.sh', 'compare-3.sh', 'run102.sh', 'run102b.sh', 'sum102.py', 'sum102b.py', 'old-cases.sh',
           'patch-rule2.py', 'patch-brute.py', 'ringsq.before-rule2.py.txt', 'ringsq.before-brute.py.txt']
OUTS = ['compare-1.out', 'compare-2.out', 'compare-3.out', 'old-cases.out', 'control-4-7-3-3.out', 'dry-6-17-5-3.out', 'dryb-6-17-5-3.out', 'patterns-6-17-5-3.out',
        'full-6-17-5-3.out', 'full-6-17-5-3.others.out', 'full-6-17-5-3.times', 'fullb-6-17-5-3.out', 'fullb-6-17-5-3.times'] \
       + ['full-6-17-5-3.p9-part-%d-of-5.out' % i for i in range(1, 6)] + ['fullb-6-17-5-3.part-%d-of-6.out' % i for i in range(1, 7)] \
       + sorted('old/' + os.path.basename(x) for x in glob.glob(W + 'old/*'))
assert len([x for x in OUTS if x.startswith('old/')]) == 21, len(OUTS)
copies = {}; renamed = 0
for f in SCRIPTS:
    t = rd(f); n = t.count('/home/agent2/crosses-102/') + t.count('~/crosses-102'); renamed += n
    copies[f] = t.replace('/home/agent2/crosses-102/', '/home/agent2/crosses-dims/alike/ringsq/').replace('~/crosses-102', '~/crosses-dims/alike/ringsq'); assert 'crosses-102' not in copies[f], f
    if f.endswith('.py'): compile(copies[f], f, 'exec')
assert renamed == 11, renamed                                    # (eleven mentions in ten scripts, counted on 15 December 2026)
for f in OUTS: assert 'crosses-102' not in rd(f) and '/tmp/' not in rd(f), f
# ---- (2) the table of small cases
patch('alike/small-cases.py', [
 ("def sieved(n, k, h):", "def six_rings(n, k, h):                     # 102 points, five neighbours, three layers: the summary of ringsq.py's run through all patterns of six rings of 17 (and the argument in the write-up)\n"
  "    if (n, k, h) != (102, 5, 3): return False\n"
  "    f = '/home/agent2/crosses-dims/alike/ringsq/fullb-6-17-5-3.out'\n"
  "    if not os.path.exists(f): return False\n"
  "    t = open(f, encoding='utf-8').read()\n"
  "    return 'patterns of sizes that join the rings: 639, all looked at; every graph asked for all three numbers' in t and 'pass modulo Q: 0; of these pass in floating point too: 0; with a packing: 0; none: 0; not decided: 0' in t\n"
  "def sieved(n, k, h):"),
 ("    elif (n, k, h) in searched and searched[(n, k, h)][1] == 0: how = 'not a prime; searched: none of the %d graphs of the list (vt-search.out)' % searched[(n, k, h)][0]\n",
  "    elif six_rings(n, k, h) and seq[0] % 17 and seq[1] % 17: how = '6 times the prime 17: a graph on it with all points alike is connected (its parts would have 34 points, which is settled) and has a symmetry of order 17 that moves every point, so it is made of six rings of 17; 17 divides neither number of centres, so every one of the three numbers that three layers need must be an eigenvalue of the table B_1; and no graph of six rings of 17 has all three (alike/ringsq/: every pattern of sizes, in exact arithmetic modulo a prime)'\n"
  "    elif (n, k, h) in searched and searched[(n, k, h)][1] == 0: how = 'not a prime; searched: none of the %d graphs of the list (vt-search.out)' % searched[(n, k, h)][0]\n"),
])
# ---- (3) the finishing script
patch('finish.sh', [
 ("cmp $A/small-cases-101.out alike/small-cases-101.out; echo '   the count of the layers up to 54 points, up to 97, up to 101 and up to 120: as kept",
  "cmp $A/small-cases-101.out alike/small-cases-101.out; nice -n 15 $PY alike/small-cases.py 109 > $A/small-cases-109.out 2>&1; cmp $A/small-cases-109.out alike/small-cases-109.out; echo '   the count of the layers up to 54 points, up to 97, up to 101, up to 109 and up to 120: as kept"),
 ("nice -n 15 $PY page/coxeter-picture.py | tail -1\n",
  "mkdir -p $A/ringsq; cp alike/ringsq/ringsq.c alike/ringsq/ringsq.py alike/ringsq/packing.py $A/ringsq/; gcc -O2 -DQ=1990674841 -o $A/ringsq/ringsq $A/ringsq/ringsq.c; nice -n 15 $PY $A/ringsq/ringsq.py 4 7 3 3 tag=control | sed 's/ ([0-9]* s)$//' > $A/ringsq-control.out; cmp $A/ringsq-control.out <(sed 's/ ([0-9]* s)$//' alike/ringsq/control-4-7-3-3.out); nice -n 15 $PY alike/ringsq/sum102.py > $A/sum102.out 2>&1; cmp $A/sum102.out alike/ringsq/full-6-17-5-3.out; nice -n 15 $PY alike/ringsq/sum102b.py > $A/sum102b.out 2>&1; cmp $A/sum102b.out alike/ringsq/fullb-6-17-5-3.out; echo '   six rings of 17 (102 points): the C program compiled and its control again (four rings of 7: the Coxeter graph alone), and the two summaries made again from the parts and held against the plans, as kept (each of the two runs took under twenty minutes of six processes, the comparisons with the older sieve some minutes more: their print-outs are kept)'\n"
  "nice -n 15 $PY page/coxeter-picture.py | tail -1\n"),
])
# ---- (4) the list of what is copied
patch('publish-crosses.py', [
 ("PICTURES = ['three-layers.png', 'paper/crosses.pdf']\n",
  "RINGSQ = %r\n" % (SCRIPTS + OUTS) +
  "LIST += ['patch-rings-23.py', 'alike/small-cases-109.out'] + ['alike/ringsq/' + x for x in RINGSQ]          # 102 points: the C program, its driver, its tests and print-outs (not the compiled program)\n"
  "PICTURES = ['three-layers.png', 'paper/crosses.pdf']\n"),
])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-28s patterns found; %d characters' % (name, len(s)))
print('to copy into alike/ringsq/: %d scripts (%d mentions of the working folder renamed) and %d print-outs' % (len(SCRIPTS), renamed, len(OUTS)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    assert not os.path.exists(NEW), 'alike/ringsq/ is there already'
    os.makedirs(NEW + 'old')
    for f, t in copies.items(): open(NEW + f, 'w', encoding='utf-8').write(t)
    for f in SCRIPTS:
        if f.endswith('.sh'): os.chmod(NEW + f, 0o755)
    for f in OUTS: shutil.copy2(W + f, NEW + f)
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')

"""patch-rings-8.py [write] : 55 POINTS.  Found on 14 December 2026 after the referee's fifteenth look: five rings of 11 points with six
neighbours (523,169,929,550 graphs, too many for rings.py) yield to two cuts made BEFORE the sieve, in alike/rings2.py:
  the traces: where the numbers left to the sieve are as many as the rings, or one fewer, the sum of the squares of the eigenvalues is fixed
              by their sum, and that is a condition on the pattern of sizes and on the sets inside the rings;
  the multipliers: multiplying every jump by the same number gives the same graph, so a 1 is put in one set.
This patch is the PROGRAMS' part only (the words follow in patch-rings-9.py, after the referee's sixteenth look): alike/small-cases.py takes
a print-out of rings2.py's (the summary that alike/rings2-sum.py makes of the parts) as it takes one of rings.py's, and says which program;
its print-outs are made again by finish.sh.  It refuses to write unless the summary's last line says that nothing passes.
All patterns are asserted first; files are written at the end, and only with "write"."""
import sys, re
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
last = open(D + 'alike/rings2-5-11-6-4.out', encoding='utf-8').read().rstrip('\n').split('\n')[-1]
assert re.fullmatch(r'5 rings of 11 points, 6 neighbours, 4 layers: \d+ graphs in all, in \d+ patterns; ruled out by the traces: \d+ graphs in \d+ patterns; left: \d+ graphs in \d+ patterns, \d+ after a 1 is put in one set; put through the sieve \(with the F that the traces ask for, where they ask\): \d+; pass the sieve: 0; with a packing: 0; none: 0; not decided: 0; the least margin by which a graph fails the sieve: [\d.e+-]+', last), last
patch('alike/small-cases.py', [
 ("def sieved(n, k, h):                        # c times a prime: is every number of rings up to c ruled out (theorem, two rings, rings.py's print-outs)?\n",
  "def sieved(n, k, h):                        # c times a prime: is every number of rings up to c ruled out (theorem, two rings, print-outs of rings.py or rings2.py)?\n"),
 ("    used = []\n    for cc in range(3, c + 1):\n", "    used = []; progs = []\n    for cc in range(3, c + 1):\n"),
 ("        f = '/home/agent2/crosses-dims/alike/rings-%d-%d-%d-%d.out' % (cc, p, k, h)\n"
  "        if not (os.path.exists(f) and 'pass the sieve: 0; with a packing: 0; none: 0; not decided: 0;' in open(f, encoding='utf-8').read().rstrip('\\n').split('\\n')[-1]): return None\n"
  "        used.append(cc)\n    return p, c, used\n",
  "        for prog in ('rings', 'rings2'):           # rings2.py: the same sieve after two cuts, for five rings of 11 (its print-out here is the summary of its parts, by rings2-sum.py)\n"
  "            f = '/home/agent2/crosses-dims/alike/%s-%d-%d-%d-%d.out' % (prog, cc, p, k, h)\n"
  "            if os.path.exists(f) and 'pass the sieve: 0; with a packing: 0; none: 0; not decided: 0;' in open(f, encoding='utf-8').read().rstrip('\\n').split('\\n')[-1]: break\n"
  "        else: return None\n"
  "        used.append(cc)\n"
  "        if prog + '.py' not in progs: progs.append(prog + '.py')\n"
  "    return p, c, used, progs\n"),
 ("        p_, c_, used_ = sieved(n, k, h)\n", "        p_, c_, used_, progs_ = sieved(n, k, h)\n"),
 ("and no graph of %s rings of %d passes the sieve of rings.py (one ring: the theorem; two: the statement on two rings)' % (c_, p_, p_, c_, ' or '.join(map(str, used_)), p_)\n",
  "and no graph of %s rings of %d passes the sieve of %s (one ring: the theorem; two: the statement on two rings)' % (c_, p_, p_, c_, ' or '.join(map(str, used_)), p_, ' and '.join(progs_))\n"),
])
for name, s in files.items(): compile(s, name, 'exec'); print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')

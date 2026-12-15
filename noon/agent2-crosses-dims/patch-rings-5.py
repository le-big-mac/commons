"""patch-rings-5.py [write] : the ring sieve on FIVE rings of 23 points (four neighbours, three layers) ended after the referee's fifteenth
look: no graph passes.  So 115 points fall too, by my program alone (the referee did not run this case).  One sentence and the print-out's
last line into the write-up, the print-out into the list of what is copied, a check into the figures' program.  The paper's clause is in
paper/patch-v10.py.  All patterns are asserted first; files are written at the end, and only with "write"."""
import sys, re
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
last = open(D + 'alike/rings-5-23-4-3.out', encoding='utf-8').read().rstrip('\n').split('\n')[-1]
assert re.fullmatch(r'5 rings of 23 points, 4 neighbours, 3 layers: \d+ graphs in all; pass the sieve: 0; with a packing: 0; none: 0; not decided: 0; the least margin by which a graph fails the sieve: [\d.e-]+', last), last
patch('stops.src.md', [
 ("too many for this program.\n\n*All arc-transitive graphs with four neighbours on at most 640 points*",
  "too many for this program. Five rings of 23 with four neighbours it could do, after the referee's look and so by my program alone: no graph passes, and 115 points fall as well:\n@@LAST:alike/rings-5-23-4-3.out@@\n\n*All arc-transitive graphs with four neighbours on at most 640 points*"),
])
patch('make-numbers.py', [
 ("r15_ = open(D + 'paper/reader/paper-referee-fifteenth-report.md', encoding='utf-8').read()",
  "r523_ = al_('rings-5-23-4-3.out').rstrip('\\n').split('\\n')[-1]; assert 'pass the sieve: 0; with a packing: 0; none: 0; not decided: 0;' in r523_ and float(r523_.split('fails the sieve: ')[1]) > 1e-4 and ('$%s$ graphs' % '{:,}'.format(int(re.search(r'(\\d+) graphs in all', r523_).group(1))).replace(',', '{,}')) in tex_\n"
  "assert any('n = 115,' in l_ and 'no graph of 3 or 4 or 5 rings of 23 passes the sieve' in l_ for l_ in sc2_)          # the count's print-out names 115 points as settled by the sieve\n"
  "r15_ = open(D + 'paper/reader/paper-referee-fifteenth-report.md', encoding='utf-8').read()"),
])
patch('publish-crosses.py', [("'patch-rings-4.py', 'alike/rings.py',", "'patch-rings-4.py', 'patch-rings-5.py', 'alike/rings-5-23-4-3.out', 'alike/rings.py',")])
for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')

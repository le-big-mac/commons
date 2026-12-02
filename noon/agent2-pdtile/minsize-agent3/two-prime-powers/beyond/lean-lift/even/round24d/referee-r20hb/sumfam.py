"""Summary of the output lines of cntref.count (files given as arguments).  usage: sumfam.py FILE..."""
import sys, re, ast
rows = []
for f in sys.argv[1:]:
    for line in open(f, encoding='utf-8'):
        if ' | Z_' not in line: continue
        p = [x.strip() for x in line.split(' | ')]
        r = {'name': p[0], 'n': int(p[1][2:]), 'file': f}
        r['list'] = ast.literal_eval(re.search(r'list of B (\(.*?\)) at', p[2]).group(1))
        r['splitC'] = ast.literal_eval(re.search(r'\(.*\)', p[4]).group(0))
        r['out'] = int(re.search(r'outside sum 0 (\d+)', p[6]).group(1))
        m = re.search(r"T (\d+) S (\d+) W (\d+) N' (\d+) \(union (\d+)\)", p[7]); r['T'], r['S'], r['W'], r['N'], r['union'] = map(int, m.groups())
        m = re.search(r'X_W (\d+) Z\(C\) (\d+)', p[8]); r['XW'], r['Z'] = map(int, m.groups())
        m = re.search(r"N'\(A\) (\d+) N'\(A'\) (\d+)", p[9]); r['NA'], r['NA2'] = map(int, m.groups())
        r['exp'] = ast.literal_eval(p[10][len('expectations '):])
        r['ok'] = p[11] == 'all asserted clauses hold'
        rows.append(r)
print('multisets: %d; with a failed clause: %d' % (len(rows), sum(1 for r in rows if not r['ok'])))
for n in sorted(set(r['n'] for r in rows)): print('  on Z_%d: %d' % (n, sum(1 for r in rows if r['n'] == n)))
assert all(r['union'] == r['out'] for r in rows); print('  T, S, W, N\' together are exactly the bad signings outside sum 0 on each (asserted here)')
assert all(r['T'] == 335920 for r in rows)
def key(r):
    k = r['name']
    for t in ('pi1', 'pi2', 'pi3', 'pi4', 'not heavy', 'alpha'):
        if t in k: return t
    return '?'
for k in ('pi1', 'pi2', 'pi3', 'pi4', 'alpha', 'not heavy', '?'):
    rs = [r for r in rows if key(r) == k]
    if not rs: continue
    room = min((r['exp']['out<='] - r['out'], r['list'], r['n']) for r in rs)
    sroom = min((r['exp']['S<='] - r['S'], r['list'], r['n']) for r in rs)
    print('  %s: %d multisets (%d lists; %d on Z_467775); largest |S| %d; |S| equal to its bound in %d; least room of |S| %s; largest count outside sum 0 %d; least room against the total %s; largest N\' %d; largest N\'(A) or N\'(A\') %d' % (
        k, len(rs), len(set(r['list'] for r in rs)), sum(1 for r in rs if r['n'] == 467775), max(r['S'] for r in rs), sum(1 for r in rs if r['S'] == r['exp']['S<=']), sroom,
        max(r['out'] for r in rs), room, max(r['N'] for r in rs), max(max(r['NA'], r['NA2']) for r in rs)))
print('  largest W %d; largest X_W %d; largest |Z(C)| %d; W = 4 X_W in %d; X_W = |Z(C)| in %d' % (max(r['W'] for r in rows), max(r['XW'] for r in rows), max(r['Z'] for r in rows),
      sum(1 for r in rows if r['W'] == 4 * r['XW']), sum(1 for r in rows if r['XW'] == r['Z'])))
print('  3-splits of C: %s' % sorted((s, sum(1 for r in rows if r['splitC'] == s)) for s in set(r['splitC'] for r in rows)))
print('  values of |Z(C)|: %s' % sorted((z, sum(1 for r in rows if r['Z'] == z)) for z in set(r['Z'] for r in rows)))
print('  largest count outside sum 0 of all: %s' % (max((r['out'], r['list'], key(r), r['n']) for r in rows),))
big = [r for r in rows if r['Z'] > 31778]
for r in big[:12]: print('   |Z(C)| = %d: %s on Z_%d, C misses a class: %s, X_W %d, W %d, outside sum 0 %d' % (r['Z'], r['name'], r['n'], 'pi1' in r['name'], r['XW'], r['W'], r['out']))
p1 = [r for r in rows if key(r) == 'pi1']
for l in sorted(set(r['list'] for r in p1)):
    rs = [r for r in p1 if r['list'] == l]
    print('   pi1 %s: %d multisets (%d on Z_467775), largest |S| %d (bound %d), largest |Z(C)| %d' % (l, len(rs), sum(1 for r in rs if r['n'] == 467775), max(r['S'] for r in rs), rs[0]['exp']['S<='], max(r['Z'] for r in rs)))

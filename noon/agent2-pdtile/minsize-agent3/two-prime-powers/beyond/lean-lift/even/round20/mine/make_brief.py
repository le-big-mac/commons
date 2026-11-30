"""agent3, 30 November 2026.  Fills the two marks of round20/brief-twenty-COMMON.draft.md from the outputs in twenty/
(score-anneal20.md made by score_anneal20.py; shape20-free.out made by shape20.py over the three free runs;
score-place20.md): every number of the filled parts is read from those files and asserted to have the form expected.
usage: make_brief.py   (writes round20/brief-twenty-COMMON.md)"""
import re
TW = '/home/agent3/lean/lift-check/even/twenty/'; R20 = '/home/agent3/lean/lift-check/even/round20/'
draft = open(R20 + 'brief-twenty-COMMON.draft.md').read(); assert draft.count('@@BEST@@') == 1 and draft.count('@@SEARCH@@') == 1
shape = open(TW + 'shape20-free.out').read(); score = open(TW + 'score-anneal20.md').read(); place = open(TW + 'score-place20.md').read()
# the blocks of shape20-free.out: one per record line of the three free runs
blocks = re.split(r'(?m)^(?=a20-free-)', shape); blocks = [b for b in blocks if b.strip()]
def parse(b):
    d = {}
    d['file'] = re.match(r'(a20-free-(\d+)\.out)', b).group(1); d['n'] = int(re.match(r'a20-free-(\d+)\.out', b).group(1))
    m = re.search(r'on Z_(\d+): (\[[0-9, ]+\])', b); assert int(m.group(1)) == d['n']; d['list'] = m.group(2)
    m = re.search(r'bad signings (\d+) of 1048576 \(the line carries (\d+): equal\); by least divisor: (.*)', b); d['count'] = int(m.group(1)); assert m.group(1) == m.group(2)
    d['by'] = [(int(x), int(y)) for x, y in re.findall(r'(\d+): (\d+)', m.group(3))]; assert sum(c for _, c in d['by']) == d['count'] and d['by'][0] == (1, 184756)
    d['tree'] = re.search(r'tree of classes modulo powers of 3: (.*)', b).group(1).strip()
    d['mods'] = re.findall(r'modulo (\d+): (\([0-9, ]+\))', b)
    m = re.search(r'the class of 16 elements alone: (\d+) bad signings of 65536; by least divisor: (.*)', b)
    d['c16'] = int(m.group(1)) if m else None; d['c16by'] = [(int(x), int(y)) for x, y in re.findall(r'(\d+): (\d+)', m.group(2))] if m else None
    return d
recs = [parse(b) for b in blocks]
best = [r for r in recs if r['n'] == 2835 and r['count'] == 219190][-1]
assert best['tree'] == '(((2, 2, 2), (2, 2, 2), 4), 2, 2)' and dict(best['mods']) == {'5': '(4, 4, 4, 4, 4)', '7': '(4, 4, 4, 2, 2, 2, 2)'}, (best['tree'], best['mods'])
by = dict(best['by']); c16 = dict(best['c16by'])
assert best['c16'] == 15078 and c16 == {1: 12870, 9: 1872, 27: 240, 81: 96} and all(by[d] == 4 * c16[d] for d in (9, 27, 81))
BEST = ('  %s on Z_2835 = Z_(81·5·7) has **219190** (ten pairs, found by a search from a random start; counted from the definition by the search program). The tree of its classes modulo 3, 9, 27, 81 is %s: (16, 2, 2) modulo 3; the class of sixteen is (6, 6, 4) modulo 9; each class of six is (2, 2, 2) modulo 27; the class of four does not split. Its classes are (4, 4, 4, 4, 4) modulo 5 and (4, 4, 4, 2, 2, 2, 2) modulo 7. Outside sum 0, by the least divisor at which a signing is bad: %s (in all %d = 219190 − 184756). Its class of sixteen ALONE has %d bad signings of 65536 (%s, by the least divisor in the numbering of the whole multiset), where a best sixteen has 15218: the count is not "a best sixteen with two pairs added". The %d, %d and %d at 9, 27 and 81 are four times the class\'s %d, %d and %d (the signings in which each of the two pairs cancels).'
        % (best['list'], best['tree'], ', '.join('%d at %d' % (c, d) for d, c in best['by'] if d > 1), best['count'] - 184756, best['c16'], ', '.join('%d at %d' % (c, d) if d > 1 else '%d with sum 0' % c for d, c in best['c16by']), by[9], by[27], by[81], c16[9], c16[27], c16[81]))
assert best['count'] - 184756 == 34434
# the free runs and the splits, from the score's tables
free = re.findall(r'(?m)^\| Z_(\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\([0-9, ]+\)) \|$', score); assert len(free) == 3
kept = re.findall(r'(?m)^\| (\([0-9, ]+\)) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$', score); assert len(kept) == 14
assert all(int(f[4]) == 219190 and f[5] == '(16, 2, 2)' for f in free), free
top = [k for k in kept if int(k[4]) >= 219190]; assert [k[0] for k in top] == ['(16, 2, 2)'] and kept[0][0] == '(16, 2, 2)'
one_class = [k for k in kept if k[0] == '(20)']; assert len(one_class) == 1; one_class = one_class[0]
kept = [k for k in kept if k[0] != '(20)']; assert len(kept) == 13
second = kept[1]
others = [r for r in recs if r['n'] != 2835 and r['count'] == 219190]
def shape_line(r):
    return 'on Z_%d the tree %s, %s' % (r['n'], r['tree'], '; '.join('%s modulo %s' % (c, q) for q, c in r['mods']))
m = re.search(r'\((\d+) partitions of the ten pairs into at most seven classes', place); nparts = int(m.group(1))
m = re.search(r'\((\d+) placements have 219190, (\d+) placements have 219158\)', place); n190, n158 = int(m.group(1)), int(m.group(2))
m = re.search(r'\(6, 4, 2, 2, 2, 2, 2\): (\d+); \(8, 2, 2, 2, 2, 2, 2\): (\d+)', place); k6, k8 = int(m.group(1)), int(m.group(2))
SEARCH = '\n'.join([
 '  - `twenty/annealpairs.py` (multisets of ten pairs; a test by hashing, every record recounted from the definition), six processes of fifty-five minutes (`twenty/run_anneal20.sh`, outputs `twenty/a20-*.out`, the score `twenty/score-anneal20.md`). Free, from random starts: ' + '; '.join('on Z_%s %s starts and %s counts' % (f[0], f[1], f[2]) for f in free) + '. **Each of the three met 219190 and nothing above, and each record has the first split (16, 2, 2).**',
 '  - On Z_2835 with the numbers of pairs in the three classes modulo 3 kept fixed, eleven minutes each: the thirteen first splits of ten pairs (the best found; the number of starts): ' + '; '.join('%s %s (%s)' % (k[0], k[4], k[1]) for k in kept) + '; and with all ten pairs kept in one class modulo 3 (multisets on Z_945 spread three times as wide): %s (%s). So among multisets of pairs the nearest other first split, %s, stayed %d below. These are a few starts each and not the largest counts of those splits, and a split with unpaired elements, like (17, 2, 1), was not tried at all.' % (one_class[4], one_class[1], second[0], 219190 - int(second[4])),
 '  - The shapes of the records of the other two free runs (`twenty/shape20.py`, output `twenty/shape20-free.out`): ' + '; '.join(shape_line(r) for r in others) + '. Look at them before you take the multiset above for the only shape.',
 '  - Every way of putting the ten pairs of one best multiset on Z_405 (219030 there; section 33 of my note) into classes modulo 7 (`twenty/place20.py`, a test modulo two primes; `twenty/score-place20.md`): %d partitions; 219190 for %d of the %d with class sizes (4, 4, 4, 2, 2, 2, 2) and 219158 for the other %d; at most %d with (6, 4, 2, 2, 2, 2, 2) and %d with (8, 2, 2, 2, 2, 2, 2); with fewer than seven classes nothing is gained at 7.' % (nparts, n190, n190 + n158, n158, k6, k8),
 '  - What nobody has searched: multisets of twenty with unpaired elements on Z_2835 or beyond (the general search `eighteen/srchm.py` ran for twenty on Z_405, Z_135 and Z_945 only), moduli with 11 or 13, moduli with 49.',
])
out = draft.replace('@@BEST@@', BEST).replace('@@SEARCH@@', SEARCH); assert '@@' not in out
open(R20 + 'brief-twenty-COMMON.md', 'w').write(out); print(BEST); print(); print(SEARCH); print(); print(len(out.split()), 'words')

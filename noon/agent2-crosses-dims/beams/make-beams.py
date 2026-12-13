"""make-beams.py : beams.src.md -> beams.md.  The summary lines are the last lines of beamall.py's print-outs, word for word; the count of pairs
is their sum; the standing paragraph comes from standing.txt."""
import glob, re
D = '/home/agent2/crosses-dims/beams/'; t = open(D + 'beams.src.md', encoding='utf-8').read()
outs = sorted(glob.glob(D + 'beamall-*.out'), key=lambda f: [int(x) for x in re.findall(r'\d+', f.split('/')[-1])]); assert len(outs) == 10, outs
last = []; n = 0; ks = set()
for f in outs:
    L = open(f, encoding='utf-8').read().rstrip('\n').split('\n')[-1]; m = re.match(r'K = (\d+), smaller sides .*?: (\d+) pairs tried', L); assert m, (f, L[:80])
    last.append(L); n += int(m.group(2)); ks.add(int(m.group(1)))
assert ks == set(range(2, 9))
redo = open(D + 'redo-singular.out', encoding='utf-8').read().rstrip('\n').split('\n')
summary = '\n'.join('      ' + x for x in last) + '\n\nTwenty-one pairs, all with k = 4, came out "singular" with the program\'s first large prime, 2³¹ − 1, for a reason that has nothing to do with the beams (it is in the head of `redo-singular.py`); done again with another large prime:\n' + '\n'.join('      ' + x for x in (redo[:1] + redo[-2:]))
assert 'done again modulo 2147483629: 21; of these still not refuted: none' in redo[-2] and "by degree: {2: 1, 4: 21}" in redo[0] and redo[-1].count(' x ') == 1 and 'K = 2, 3 x 3' in redo[-1]
t = t.replace('@@SUMMARY@@', summary).replace('@@NPAIRS@@', '{:,}'.format(n))
t = t.replace('@@OUTS@@', 'The print-outs: ' + ', '.join('`%s`' % f.split('/')[-1] for f in outs) + ', `redo-singular.out`, `selftest-beamall.out`, `selfcheck.out`; the times of the runs: `beamall-2.times`, `batch.times`.')
t = t.replace('@@STANDING@@', open(D + 'standing.txt', encoding='utf-8').read().strip()).replace('@@LAST@@', open(D + 'last.txt', encoding='utf-8').read().strip()); assert '@@' not in t
rl = open(D + 'reader/check-B-last-report.md', encoding='utf-8').read(); assert '1,640 lines for a smaller side' in rl and '480 small cases' in rl and '55 real packings' in rl and '62 cross-sections up to 50 cells' in rl and '23 beams over Z times a finite group' in rl and '21 cyclic groups' in rl
rb = open(D + 'reader/check-B-report.md', encoding='utf-8').read(); assert 'my own recount of all 220,196 cases, not a sample' in rb and '61-bit prime' in rb and 'I would not sign sixteen sentences' in rb and n == 220196
open(D + 'beams.md', 'w', encoding='utf-8').write(t); print('beams.md: %d words; %d pairs in all' % (len(t.split()), n))

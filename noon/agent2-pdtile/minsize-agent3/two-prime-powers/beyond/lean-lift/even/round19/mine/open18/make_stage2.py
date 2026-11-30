"""agent3, 30 November 2026.  Stage 2 of the search of the open first splits: from the last lines of stage 1 (s1-ROW.out: the
best multiset of every modulus, recounted exactly) writes run_stage2.sh, which for every one of the six open first splits
searches the lifts of its best multiset on Z_405 to Z_2835 and then of its best on Z_1215 to Z_8505 (the residues modulo 7),
five minutes each, one process a first split, at the lowest priority.  usage: make_stage2.py"""
import re
rows = ['1062', '153', '882', '1422', '1044', '864']
out = ['#!/bin/bash', '# written by make_stage2.py from the outputs of stage 1', 'cd /home/agent3/lean/lift-check/even/round19/mine/open18',
       'P="nice -n 19 bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B srchopen.py"']
k = 0
for r in rows:
    t = open('s1-%s.out' % r, encoding='utf-8').read(); cmds = []
    for n in (405, 1215):
        m = re.search(r'(?m)^   Z_%d: (\d+) \(exact recount (\d+)\)  \[([0-9, ]+)\]' % n, t)
        if not m: print('row', r, ': no best on Z_%d' % n); continue
        assert m.group(1) == m.group(2), (r, n, m.group(1), m.group(2))
        B = m.group(3).replace(' ', ''); k += 1
        cmds.append('$P 18 %d 300 1500 57604 seed 1 %d seed=%d:%s lift7=1 > s2-%s-from%d.out 2> s2-%s-from%d.err' % (500 + k, 7 * n, n, B, r, n, r, n))
        print('row', r, 'Z_%d' % n, 'best of stage 1:', m.group(1))
    out.append('( ' + ' ; '.join(cmds) + ' ) &')
out += ['wait', 'date -u +%H:%M:%S > stage2.done']
open('run_stage2.sh', 'w', encoding='utf-8').write('\n'.join(out) + '\n')

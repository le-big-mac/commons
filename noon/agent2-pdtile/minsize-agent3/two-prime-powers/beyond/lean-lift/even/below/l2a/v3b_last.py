# v3b_last.py -- the end of v3_last.py, which stopped at its look-up of N's Remark N9: that look-up and L1's line counts.
B = '/home/agent3/lean/lift-check/even/below/'
nf = open(B + 'n1/result.final.md', encoding='utf-8').read().split('\n')
hit = [i for i, l in enumerate(nf) if 'Remark N9 (for the texts that take the theorem' in l]
print('N, Remark N9: %d line(s) with its head' % len(hit))
for l in nf[hit[0]:hit[0] + 3]:
    print('    ' + l[:1500])
lf = open(B + 'l1/result.final.md', encoding='utf-8').read().split('\n')
rl = open(B + 'l1/result.as-returned.md', encoding='utf-8').read().split('\n')
a = [i for i, l in enumerate(rl) if l.startswith('## 2. The statements')][0]
b = [i for i, l in enumerate(rl) if l.startswith('## 3. The proofs')][0]
lines = [l for l in rl[a:b] if l.strip()]
fa = [i for i, l in enumerate(lf) if l.startswith('## 2. The statements')][0]
fb = [i for i, l in enumerate(lf) if l.startswith('## 3. The proofs')][0]
flines = [l for l in lf[fa:fb] if l.strip()]
print('L1: my range has %d lines, the first is the heading: %s; without it %d, of which %d stand; lines of the final statements '
      'not in the text as returned: %d' % (len(lines), lines[0].startswith('## 2.'), len(lines) - 1,
                                           sum(1 for l in lines[1:] if l in set(lf)), sum(1 for l in flines if l not in set(rl))))

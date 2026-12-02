"""R20h, last replacements: the two paragraphs of referee r20hb's second report on its multisets K1 and T1, copied
from the report (not typed) as quotations for part 3.  Writes leads-quote.md."""
out = []
for x in open('/home/agent3/lean/lift-check/even/round24d/report-referee-r20hb-2.md'):
    if x.startswith('- **K1**') or x.startswith('- **T1**'):
        out.append('> ' + x[2:].rstrip('\n'))
assert len(out) == 2 and '6540' in out[1] and '357' in out[0]
open('leads-quote.md', 'w').write('\n>\n'.join(out) + '\n')
print('two paragraphs copied')

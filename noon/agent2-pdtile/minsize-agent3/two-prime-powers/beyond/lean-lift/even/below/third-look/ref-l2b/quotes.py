# Every stretch between quote marks in the lines with "+" of the sentence diff: where does it stand?
import re
B = '/home/agent3/lean/lift-check/even/below/'
src = {
    'T200.final': B + 't200/result.final.md',
    'N.final': B + 'n1/result.final.md',
    'L1.final': B + 'l1/result.final.md',
    'R.final': B + 'r/result.final.md',
    'T24.final': '/home/agent3/lean/lift-check/even/round24e/t24/result.final.md',
    'l2ba-1': B + 'report-referee-l2ba.md',
    'l2bb-1': B + 'report-referee-l2bb.md',
    'l2bc-1': B + 'report-referee-l2bc.md',
    'l2ba-2': B + 'report-referee-l2ba-2.md',
    'l2bb-2': B + 'report-referee-l2bb-2.md',
    'l2bc-2': B + 'report-referee-l2bc-2.md',
    'text.2nd': B + 'l2b/result.as-at-second-look.md',
    'text.returned': B + 'l2b/result.as-returned.md',
    'plan': B + 'plan-tail/plan-tail.md',
    'inputs200.out': B + 't200/inputs200.out',
}
def norm(s):
    return re.sub(r'\s+', ' ', s).strip()
T = {k: norm(open(v, encoding='utf-8').read()) for k, v in src.items()}
# joined '+' lines of the diff (a sentence to a line; a quotation may run over lines, so join the runs)
lines = open(B + 'third-look/changes-l2b.sentences.diff', encoding='utf-8').read().split('\n')
runs, cur = [], []
for l in lines[2:]:
    if l.startswith('+'):
        cur.append(l[1:])
    else:
        if cur:
            runs.append(' '.join(cur)); cur = []
if cur:
    runs.append(' '.join(cur))
n = 0
for r in runs:
    segs = r.split('"')
    for i in range(1, len(segs), 2):
        q = norm(segs[i])
        if len(q) < 4:
            continue
        n += 1
        where = [k for k, t in T.items() if q in t]
        print(('%3d ' % n) + ('FOUND in ' + ', '.join(where) if where else 'NOT FOUND anywhere') + ' :: "' + q[:150] + ('…' if len(q) > 150 else '') + '"')
print('stretches looked up:', n)

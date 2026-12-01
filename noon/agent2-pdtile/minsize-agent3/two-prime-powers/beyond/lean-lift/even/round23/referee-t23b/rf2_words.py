# second look: for every old line that is not identical in the new file, the stretches of words that were REMOVED or REPLACED
# (insertions alone are not shown), so that every change of the text as returned can be read
import difflib, sys
old = open('../t23/result.as-returned.md', encoding='utf-8').read().split('\n')
new = open('../t23/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
lo, hi = int(sys.argv[1]), int(sys.argv[2])
newidx = {}
for j, l in enumerate(new):
    newidx.setdefault(l[:38], []).append(j)
nrem = 0
for i, l in enumerate(old):
    if not l.strip() or l in new or not (lo <= i + 1 <= hi):
        continue
    cands = newidx.get(l[:38], []) or [j for j, m in enumerate(new) if m[:18] == l[:18]]
    best = None
    a = l.split(' ')
    for j in cands:
        b = new[j].split(' ')
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        ops = [op for op in sm.get_opcodes() if op[0] in ('delete', 'replace')]
        cost = sum(op[2] - op[1] for op in ops)
        if best is None or cost < best[0]:
            best = (cost, j, [(op[0], ' '.join(a[op[1]:op[2]]), ' '.join(b[op[3]:op[4]])) for op in ops])
    cost, j, ops = best
    print('old line %d -> new line %d: %d removed or replaced stretch(es)%s' % (i + 1, j + 1, len(ops), '' if ops else ' (insertions only)'))
    for kind, x, y in ops:
        nrem += 1
        print('    %s: OLD [%s]' % (kind, x[:400]))
        if kind == 'replace':
            print('         NEW [%s]' % y[:500])
print('stretches removed or replaced in old lines %d to %d: %d' % (lo, hi, nrem))

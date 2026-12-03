# Word-level differences between the text as returned and as revised, for the parts given (default: 3.0 .. 7),
# with a little context; and the lines that are wholly new.
import re, sys, difflib
B = '/home/agent3/lean/lift-check/even/below/l2b/'
old = open(B + 'result.as-returned.md').read().split('\n')
new = open(B + 'result.as-at-second-look.md').read().split('\n')
def parts(lines):
    idx = [(i, l) for i, l in enumerate(lines) if re.match(r'^##+ ', l)]
    out = {}
    for j, (i, l) in enumerate(idx):
        end = idx[j + 1][0] if j + 1 < len(idx) else len(lines)
        out[re.match(r'^##+ ([0-9.]+)', l).group(1).rstrip('.')] = lines[i:end]
    return out
po, pn = parts(old), parts(new)
keys = sys.argv[1:] or ['3.0', '3.1', '3.2', '3.3', '3.4', '4', '5', '6', '7']
CT = 12
for key in keys:
    ol = [l for l in po.get(key, []) if l.strip()]; nl = [l for l in pn[key] if l.strip()]
    oset = set(ol); nset = set(nl)
    chg = [l for l in ol if l not in nset]; newl = [l for l in nl if l not in oset]
    print('=== part %s: changed or dropped lines %d; new or changed lines in the revision %d' % (key, len(chg), len(newl)))
    used = set()
    for l in chg:
        cand = [n for n in newl if n[:40] == l[:40]]
        if not cand:
            cand = difflib.get_close_matches(l, newl, n=1, cutoff=0.3)
        if not cand:
            print('  DROPPED: %s' % l[:300]); continue
        n = cand[0]; used.add(n)
        a, b = l.split(' '), n.split(' ')
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        print('  LINE begins: %s' % l[:70])
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == 'equal': continue
            print('    [%s] …%s  -{%s}  +{%s}  %s…' % (tag, ' '.join(a[max(0, i1 - CT):i1]), ' '.join(a[i1:i2]), ' '.join(b[j1:j2]), ' '.join(a[i2:i2 + CT])))
    for n in newl:
        if n not in used:
            print('  NEW LINE: %s' % n)
print('RESULT wdiff_c done')

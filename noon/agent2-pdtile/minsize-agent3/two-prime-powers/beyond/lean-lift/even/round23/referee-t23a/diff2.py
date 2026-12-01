# second look: which lines of my part changed between the text as returned and the text at the second look, and how
import difflib, re, sys
a = open('../t23/result.as-returned.md', encoding='utf8').read().split('\n')
b = open('../t23/result.as-at-second-look.md', encoding='utf8').read().split('\n')
setb = set(b)
lo, hi = int(sys.argv[1]), int(sys.argv[2])
for i in range(lo-1, hi):
    l = a[i]
    if not l.strip() or l in setb: continue
    # the closest line of b
    best = max(b, key=lambda x: difflib.SequenceMatcher(None, l[:300], x[:300]).quick_ratio() if abs(len(x)-len(l)) < 0.6*len(l)+400 else 0)
    wa = re.split(r'(\s+)', l); wb = re.split(r'(\s+)', best)
    sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
    print('--- line', i+1, 'as returned (', len(l), 'chars ) changed; new line', b.index(best)+1, '(', len(best), 'chars )')
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': continue
        ctx = ''.join(wa[max(0, i1-12):i1])
        print('   [%s] ...%s  OLD{%s}  NEW{%s}' % (tag, ctx[-70:], ''.join(wa[i1:i2])[:700], ''.join(wb[j1:j2])[:1500]))

import difflib, os, sys
H = os.path.expanduser
pairs = [('note.candidate.md','~/pq2/rule/beyond-up-sets.md'),('front.candidate.md','~/pq2/even-front.md'),('signs.candidate.md','~/pq2/rule/signs-where-it-stands.md'),('clock.candidate.md','~/door/README.md')]
for cand, old in pairs:
    a = open(H(old), encoding='utf-8').read().split('\n'); b = open('../'+cand, encoding='utf-8').read().split('\n')
    print('=====', cand, 'lines', len(a), '->', len(b))
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': continue
        if tag == 'insert':
            for j in range(j1, j2):
                l = b[j]
                if l.startswith('## 28.') or (cand.startswith('note') and j > j1 and False): pass
                print('  INSERT new line %d: %s' % (j+1, l[:150].replace('\n',' ')))
            continue
        for i, j in zip(range(i1, i2), range(j1, j2)):
            wa = a[i].split(' '); wb = b[j].split(' ')
            s2 = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
            for t, x1, x2, y1, y2 in s2.get_opcodes():
                if t == 'equal': continue
                print('  line %d %s: [...%s] -%s- +%s+' % (j+1, t, ' '.join(wa[max(0,x1-12):x1]), ' '.join(wa[x1:x2])[:300], ' '.join(wb[y1:y2])[:1500]))
        if (i2-i1) != (j2-j1): print('  (unequal block)', i1, i2, j1, j2)

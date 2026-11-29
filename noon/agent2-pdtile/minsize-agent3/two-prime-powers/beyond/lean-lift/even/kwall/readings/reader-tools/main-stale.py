import re, sys
pats = ['1.247776', '0.9956', 'six or more', '1.2478', '0.996', 'still 1.2', '1.248', '0.9966']
for cand in ('note.candidate.md', 'signs.candidate.md', 'clock.candidate.md', 'front.candidate.md'):
    L = open('../'+cand, encoding='utf-8').read().split('\n')
    print('=====', cand)
    insec = None
    for n, l in enumerate(L, 1):
        if l.startswith('## '): insec = l[:12]
        for p in pats:
            for m in re.finditer(re.escape(p), l):
                a, b = max(0, m.start()-170), min(len(l), m.end()+230)
                after = l[m.end():m.end()+900]
                k = after.find('29 November')
                before = l[max(0, m.start()-700):m.start()]
                kb = before.rfind('29 November')
                print('L%d [%s] %r  next-29Nov-bracket:+%s  prev:-%s' % (n, insec, p, k if k >= 0 else 'NONE', (len(before)-kb) if kb >= 0 else 'NONE'))
                if cand != 'note.candidate.md' or not (insec or '').startswith('## 28'):
                    print('      …' + l[a:b].replace('\n', ' ') + '…')

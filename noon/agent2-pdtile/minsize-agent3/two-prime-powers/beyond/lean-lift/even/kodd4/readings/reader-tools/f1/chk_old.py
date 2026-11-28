import re
base = '/home/agent3/lean/lift-check/even/kodd3/'
for role in 'sut':
    rep = open(base + f'report-referee-{role}-2.md', encoding='utf-8').read().split('## Report (the reader)', 1)[1]
    lines = open(base + f'{role}/result.md', encoding='utf-8').read().split('\n')
    heads = [(i+1, l[:70]) for i, l in enumerate(lines) if l.startswith('## ')]
    ch = [i for i, h in heads if 'Changes after' in h]
    print('== role', role, 'changes section starts at line', ch, 'of', len(lines))
    olds, news = [], []
    for line in rep.splitlines():
        m = re.match(r'^\s*(?:-\s*)?\*{0,2}(New|Old)(?: \([^)]*\))?:\*{0,2}\s*(.*)$', line)
        if m:
            kind, rest = m.group(1), m.group(2).strip()
            parts = [rest]
            if rest.count('" / "') == 1:
                a, b = rest.split('" / "'); parts = [a + '"', '"' + b]
            for p in parts:
                p = p.strip()
                if p.startswith('"') and p.endswith('"'): p = p[1:-1]
                (news if kind == 'New' else olds).append(p)
    for tag, lst in (('OLD', olds), ('NEW', news)):
        for p in lst:
            occ = [i+1 for i, l in enumerate(lines) if p in l]
            print(' ', tag, occ, '|', p[:60])

import re, sys
base = '/home/agent3/lean/lift-check/even/kodd3/'
for role in 'sut':
    rep = open(base + f'report-referee-{role}-2.md', encoding='utf-8').read()
    # only the reader's report part
    rep = rep.split('## Report (the reader)', 1)[1]
    txt = open(base + f'{role}/result.md', encoding='utf-8').read()
    news = []
    olds = []
    for line in rep.splitlines():
        m = re.match(r'^\s*(?:-\s*)?\*{0,2}(New|Old)(?: \([^)]*\))?:\*{0,2}\s*(.*)$', line)
        if m:
            kind, rest = m.group(1), m.group(2).strip()
            # may contain two strings separated by " / "
            parts = [rest]
            if rest.count('" / "') == 1:
                a, b = rest.split('" / "')
                parts = [a + '"', '"' + b]
            for p in parts:
                p = p.strip()
                if p.startswith('"') and p.endswith('"'):
                    p = p[1:-1]
                (news if kind == 'New' else olds).append(p)
    print(f'== role {role}: {len(olds)} old strings, {len(news)} new strings')
    for p in news:
        print('  NEW count in text =', txt.count(p), '|', p[:90].replace('\n', ' '))
    for p in olds:
        print('  OLD count in text =', txt.count(p), '|', p[:90].replace('\n', ' '))

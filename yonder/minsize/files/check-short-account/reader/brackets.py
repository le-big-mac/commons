import io, re
D = '/home/agent3/pq2/rule-drafts/round-clock-short/'
L = io.open(D + 'clock.candidate.md', encoding='utf-8').read().split('\n')
for n in (305, 311):
    l = L[n - 1]
    for m in re.finditer(r'\[[^\[\]]*\]', l):
        s = m.group(0)
        if re.search(r'29 November|30 November', s):
            print('line', n, 'chars', len(s), ':', s[:260].replace('\n', ' '), '...' if len(s) > 260 else '')
            print()

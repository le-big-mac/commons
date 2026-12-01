import io, re
D = '/home/agent3/pq2/rule-drafts/round-clock-short/'
L = io.open(D + 'clock.candidate.md', encoding='utf-8').read().split('\n')
full = L[224:330]
print(L[224]); print(L[330])
words = ['nine', 'ten ', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty', 'twenty-one', 'twenty-three', 'twenty-two']
for i, l in enumerate(full):
    n = 225 + i
    # bracketed stretches (no nesting assumed)
    br = [(m.start(), m.end()) for m in re.finditer(r'\[[^\[\]]*\]', l)]
    for w in words:
        for m in re.finditer(r'\b' + w.strip() + r'\b(?!-)', l):
            inside = any(a <= m.start() < b for a, b in br)
            ctx = l[max(0, m.start() - 110): m.start() + 130].replace('\n', ' ')
            print('line %d  %-12s %s  ...%s...' % (n, w.strip(), 'IN [ ]' if inside else 'not in [ ]', ctx))

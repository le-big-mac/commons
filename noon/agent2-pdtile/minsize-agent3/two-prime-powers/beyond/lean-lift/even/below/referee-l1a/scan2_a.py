# scan2_a.py (referee l1a, second look): (1) which statement lines changed; (2) phrases of the old state in the revised text.
import re, difflib
D = '/home/agent3/lean/lift-check/even/below/l1/'
old = open(D + 'result.as-returned.md', encoding='utf-8').read().split('\n')
new = open(D + 'result.as-at-second-look.md', encoding='utf-8').read().split('\n')
def stm(L):
    a = L.index('## 2. The statements') + 1; b = L.index('## 3. The proofs')
    return [l for l in L[a:b] if l.strip()]
so, sn = stm(old), stm(new)
print('statement lines: as returned %d, revised %d' % (len(so), len(sn)))
sm = difflib.SequenceMatcher(None, so, sn, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    for l in so[i1:i2]: print('  - old:', l[:90].replace('\n', ' '))
    for l in sn[j1:j2]: print('  + new:', l[:90].replace('\n', ' '))
# numbers of the statements: every number of the old statement lines is in the new statement text?
num = re.compile(r'\d+\.\d+|\d{3,}')
newtxt = ' '.join(sn)
missing = sorted({n for l in so for n in num.findall(l) if n not in newtxt})
print('numbers of the statements as returned that are not in the revised statements:', missing)
print()
pats = ['below 0.7934', '0.7934 can', 'for (vi): k ≤ 400)', '(in (vi): k ≤ 400)', '2.28·10', '0.840931', '0.190116459',
        'attained at t = 4)', 'closest at t = 4', 'equality at t = 4', 'likewise at 15', 'is false below 25',
        'proved here in the lines given', 'nobody has read', '0.194017540', '0.190900153', '0.190505227', '0.190307320',
        'at most 0.95238', '0.3423', '0.996881', '73 to 100', 'three finer', '25 ≤ r ≤ 199', 'unchecked by a second way',
        'equality at (1, 1, 1)', 'two programs of mine', '227', '15 were not found', 'only within one parity', 'not at m + 1',
        'is needed', 'k ≤ 100 (', 'No number of a statement']
for p in pats:
    hits = [(i, l) for i, l in enumerate(new, 1) if p in l]
    print('== "%s": %d line(s)' % (p, len(hits)))
    for i, l in hits:
        for m in re.finditer(re.escape(p), l):
            a = max(0, m.start() - 170); b = min(len(l), m.end() + 150)
            print('   [%d] …%s…' % (i, l[a:b]))

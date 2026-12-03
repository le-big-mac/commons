# look1.py -- look-ups at the sources for the revision (read only): prints the sentences around given stems, line breaks taken out.
import re, sys
B = '/home/agent3/lean/lift-check/even/below/'
def show(path, stems, before=200, after=500, maxhits=3):
    t = open(path, encoding='utf-8').read().replace('\n', ' ')
    for st in stems:
        hits = [m.start() for m in re.finditer(re.escape(st), t)]
        print('=== %s | stem %r: %d places' % (path.split('/')[-2], st, len(hits)))
        for h in hits[:maxhits]:
            print('   ...' + t[max(0, h - before): h + after] + '...')
            print()
sa = B + 'sa/result.final.md'
show(sa, ['From (J3)', 'I do NOT use its Theorem J', 'those numbers stay', 'rests on none of this'], 300, 500, 2)
show(sa, ['sac\'s own program', 'own program gave', 'referee sac'], 150, 350, 6)
t = open(sa, encoding='utf-8').read().replace('\n', ' ')
print('NP° places:', len(re.findall('NP°', t)), ' "≤ NP°":', len(re.findall('≤ NP°', t)), ' "≤ NP\\*":', len(re.findall(r'≤ NP\\\*', t)))
print('(F2) places:', len(re.findall(r'\(F2\)', t)))
for m in re.finditer(r'\(F2\)', t):
    print('   F2: ...' + t[max(0, m.start() - 160): m.start() + 200] + '...')

import re, os
ROOT = '/home/agent3/lean/lift-check/even/'
B = ROOT + 'below/'
def rd(p): return open(p, encoding='utf-8').read()
def flat(s): return re.sub(r'\s+', ' ', s)
n22 = rd(ROOT + 'round23/n22/result.final.md').split('\n')
print('N22 line 46, after the closing of the "Given":', n22[45][n22[45].index('R14a\'s Fact E16.*') + 17:][:420])
for i, l in enumerate(n22, 1):
    if re.match(r'\s*(?:- )?\*\*Lemma S22', l): print('N22 line %d: %s' % (i, l[:420]))
t21 = rd(ROOT + 'round21/t21/result.final.md').split('\n')
print('T21 line 57:', t21[56][:520])
for i, l in enumerate(t21, 1):
    if l.lstrip().startswith('- ') and re.search(r'β\(18\)', l) and i < 48: print('T21 line %d (a bullet before the lemmas with β(18)): %s' % (i, l[:420]))
t23 = rd(ROOT + 'round23/t23/result.final.md').split('\n')
print('T23 line 79:', t23[78][:620])
print()
for role in ['l1', 'l2a', 't200', 'e']:
    t = flat(rd(B + role + '/result.final.md'))
    ss = [s for s in re.split(r'(?<=[.;])\s+', t) if 'T26' in s]
    keep = ss if role in ('l1', 'l2a') else [s for s in ss if re.search(r'\*Given|GIVEN|X_I|takes? |taken', s)]
    print('== %s: %d sentences with "T26"; shown %d' % (role, len(ss), min(len(keep), 9)))
    for s in keep[:9]: print('    ', s[:360])
# the head of the final text: does it say whose form C is
new = rd(B + 't26/result.final.md').split('\n')
print('\n"form C" in the title or head:', 'form C' in new[0], 'form C' in new[2], '; "referee tb" in the head:', new[2].count('referee tb'))

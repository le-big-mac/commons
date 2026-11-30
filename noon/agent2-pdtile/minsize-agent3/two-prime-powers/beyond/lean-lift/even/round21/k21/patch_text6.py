"""Role K21.  Sixth one-off change: the proof of Proposition 4 before the proof of Proposition 5 (order only)."""
lines = open('text-2.md').read().split('\n')
i5 = [k for k, l in enumerate(lines) if l.startswith('**Proof of Proposition 5.**')]; i4 = [k for k, l in enumerate(lines) if l.startswith('**Proof of Proposition 4.**')]
assert len(i5) == 1 and len(i4) == 1 and i4[0] == i5[0] + 2 and lines[i5[0] + 1] == ''
lines[i5[0]], lines[i4[0]] = lines[i4[0]], lines[i5[0]]
open('text-2.md', 'w').write('\n'.join(lines)); print('the two proofs exchanged')

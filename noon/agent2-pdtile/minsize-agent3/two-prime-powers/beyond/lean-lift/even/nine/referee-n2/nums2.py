import re
from collections import Counter
a = open('/home/agent3/lean/lift-check/even/nine/n2/result.as-returned.md').read()
b = open('/home/agent3/lean/lift-check/even/nine/n2/result.as-at-second-look.md').read()
tok = lambda s: Counter(re.findall(r'\d+(?:[/.:]\d+)*', s))
A, B = tok(a), tok(b)
print('numeric tokens whose count went DOWN (old count -> new count):', sorted((t, A[t], B[t]) for t in A if B[t] < A[t]))
print('numeric tokens that are NEW (not in the text as returned):', sorted((t, B[t]) for t in B if t not in A))

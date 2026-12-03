import json
rows = json.load(open('sanum-10-200.json'))
bad = [r['m'] for r in rows if r['m'] >= 30 and r['x5at'] != [4, 4, 4, 4, r['m'] - 16]]
print('m >= 30 where the one-cell maximum of 5 is not at (4,4,4,4,m-16):', bad)
print('branch NS fails for group (5,1) at m:', [r['m'] for r in rows if r['g5branch'] == 'NS fails'])
r26 = [r for r in rows if r['m'] == 26][0]
print('26: U - direct =', r26['total'] - r26['g5direct'], ' direct/total =', r26['g5direct'] / r26['total'], ' 57J', r26['t57J'], ' sJ/total', r26['g5sJ'] / r26['total'], '57J/total', r26['t57J'][0] / r26['total'])
print('tail share at 40, 200:', [r['tail'] / r['total'] for r in rows if r['m'] in (40, 200)])
print('108432/NP*(26), 118578/NP*(26):', 108432 / 145308, 118578 / 145308, ' x5(26)*2^26 =', r26['x5'] * 2 ** 26)
parts = ['part0-head.md', 'part1-setting.md', 'part2-statements.md', 'part3-proofs.md', 'part4-tests.md', 'part5-8.md']
out = '\n'.join(open(p).read().rstrip('\n') + '\n' for p in parts)
out += '''
## 9. The table

NP\\*(m) for every even m from 26 to 80 and every tenth m to 200 (every even m from 10 to 200, with the terms: `np-star.tsv`; made by `mktable.py` from the output of `sanum.py`). "Group (5, 1)" is the share of U(m) carried by the prime power pattern 5 with its attached two-prime patterns, "(h)" for the branch "NS holds"; "the rest" is the other groups, the patterns with three primes or more and the tail.

'''
out += open('table.md').read()
open('result.md', 'w').write(out)
print('result.md written:', len(out), 'characters,', len(out.split()), 'words')

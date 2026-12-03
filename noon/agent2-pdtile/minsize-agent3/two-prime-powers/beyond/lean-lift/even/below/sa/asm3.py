parts = ['part0-head.md', 'part1-setting.md', 'part2-statements.md', 'part3-proofs.md', 'part4-tests.md', 'part5-8.md']
out = '\n'.join(open(p).read().rstrip('\n') + '\n' for p in parts)
out += '''
## 9. The table

NP\\*(m) for every even m from 26 to 80 and every tenth m to 200 (every even m from 10 to 200, with the terms: `np-star.tsv`; made by `mkrev.py` from the output of `sanum2.py`). "Group (5, 1)" is the share of U(m) carried by the prime power pattern 5 with its attached two-prime patterns, "(h)" for the branch "NS holds"; "the rest" is the other groups, the patterns with three primes or more and the tail. The last two columns (added after the reports) are the row of Theorem B (b): NP°(m), without Lemma J (ii) and Lemma J′ of `kpairs/p2`, and its quotient by the smaller of 0.0034766·2^m and 0.035·C(m, m/2), which is above 1 at 26 only. Against the table as returned the first eleven columns differ in the row 36 alone.

'''
out += open('table.md').read().rstrip('\n') + '\n\n'
out += open('part10-changes.md').read().rstrip('\n') + '\n'
out += '\n' + open('part11-last.md').read().rstrip('\n') + '\n'
open('result.md', 'w').write(out)
print('result.md written:', len(out), 'characters,', len(out.split()), 'words')

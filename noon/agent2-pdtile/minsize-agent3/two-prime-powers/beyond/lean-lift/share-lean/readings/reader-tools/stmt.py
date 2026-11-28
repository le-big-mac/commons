import sys
r = open('/home/agent3/lean/share-post/README.candidate.md', encoding='utf-8').read().split('\n')
o = open('/home/agent3/lean/share-post/PrintShareStatement.out', encoding='utf-8').read().split('\n')
blk = [l for l in r if l.startswith('    ')]
print('indented lines in the front page:', len(blk))
got = [l[4:] for l in blk]
want = o[:3]; want[0] = want[0].replace('@sharing_never_helps : ', '', 1)
print('equal to the first three lines of the print, the prefix "@sharing_never_helps : " removed:', got == want)
for a, b in zip(got, want):
    if a != b: print(repr(a)); print(repr(b))
print('last line of the print:', o[-2] if o[-1] == '' else o[-1])
# section 26's and the front page's axiom names
print([l for l in o if 'depends on axioms' in l])

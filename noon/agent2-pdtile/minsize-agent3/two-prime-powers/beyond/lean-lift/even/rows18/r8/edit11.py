import re
def sub(p, old, new, cnt=1):
    t = open(p).read(); assert t.count(old) == cnt, (p, old[:50], t.count(old)); open(p, 'w').write(t.replace(old, new))
sub('assemble.py', "cut = 1000 if name == 'named864.out' else 250", "cut = 1000 if name == 'named864.out' else 215")
sub('assemble.py', "cut at 250 characters", "cut at 215 characters")
p = 'part3.tpl'; t = open(p).read()
n = t.count("|no assertion|a multiset\n"); assert n == 6, n
t = t.replace("|no assertion|a multiset\n", "|no assertion\n")
open(p, 'w').write(t); print('ok')

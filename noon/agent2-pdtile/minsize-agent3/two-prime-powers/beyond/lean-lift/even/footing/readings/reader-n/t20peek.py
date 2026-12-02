import re
p='/home/agent3/lean/lift-check/even/round20/t20/result.final.md'
L=open(p,encoding='utf-8').read().split('\n')
for i,l in enumerate(L):
    if l.startswith('|') and re.search(r'\(18, ?2\)|\(17, ?3\)|\(19, ?1\)|^\| *\(20\)|split|row',l[:80]):
        print(i+1, l[:400])
# table blocks
blocks=[];cur=[]
for i,l in enumerate(L):
    if l.startswith('|'): cur.append(i)
    else:
        if cur: blocks.append((cur[0]+1,cur[-1]+1,len(cur)))
        cur=[]
print(blocks)

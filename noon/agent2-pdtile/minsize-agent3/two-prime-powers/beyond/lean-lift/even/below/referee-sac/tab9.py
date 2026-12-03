import json
from fractions import Fraction as Fr
from math import comb
NP=json.load(open('second-np.json'))
a=Fr(34766,10**7); b=Fr(35,1000)
n=0; bad=0
for ln in open('../sa/result.as-at-second-look.md',encoding='utf-8'):
    f=[x.strip() for x in ln.split('|')]
    if len(f)>=15 and f[1].isdigit() and f[2].isdigit():
        m=int(f[1]); c=NP[str(m)]['circ']; n+=1
        q='%.4f'%float(Fr(c)/min(a*2**m,b*comb(m,m//2)))
        if f[12]!=str(c) or f[13]!=q: bad+=1; print('DIFF',m,f[12],c,f[13],q)
print('rows of the table of part 9 with the two new columns compared:',n,' differences:',bad)

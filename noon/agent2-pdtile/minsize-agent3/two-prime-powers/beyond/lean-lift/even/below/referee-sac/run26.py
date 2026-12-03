# the search's multiset of 26 elements: n_d for every divisor, its pattern, and the term of Theorem A that covers it
import json
from fractions import Fraction as Fr
from mycount import *
T=Terms('mynum-10-200.json')
b=json.load(open('../search/best.json'))['26 A']
n=b['modulus']; res=b['residues']; mu=b['multiplicities']; m=sum(mu)
print('modulus',n,factor(n),'m',m,'count in best.json',b['count'])
# small checks of the counter on hand cases
Np,out=counts(25,[0,1,5,6,10,11,15,16,20,21],[1]*10)
print('ten elements of Remark A8 (2) on Z_25: N\' =',Np,' (bad at d, n_d):',out)
Np,out=counts(5,[0,1,2,3,4],[4,4,6,6,6])
print('lists (4,4,6,6,6) on Z_5: N\' =',Np,out)
Np,out=counts(n,res,mu)
print("N' =",Np, ' NP*(26) =',T.np_star(26))
tot=0; totb=Fr(0)
print('d | fully live | cells k | ranks | NSB | bad at d | n_d | term | bound (signings) | n_d/bound | share of the bound in 2^26 U')
for d in divisors(n):
    if d==1: continue
    bad,nd=out[d]
    info=structure(n,res,mu,d)
    if not info['fully_live']:
        assert nd==0
        print(d,'not fully live; bad at d:',bad,' n_d:',nd, 'cells', info['cell_sizes']); continue
    t=T.term(m,info)
    if t is None:
        print(d,'fully live, pattern not in the list (N=%d)'%info['N'],info['ranks'],'n_d',nd); continue
    name,num,den=t; bound=Fr(num,den)
    tot+=nd; totb+=bound
    print(d,'| live | k=%d'%info['k'],'|',info['ranks'],'|',info['NSB'],'|',bad,'|',nd,'|',name,'| %.1f'%float(bound),'| %.4f'%float(nd/bound) if bound else '', '| cells', info['cell_sizes'])
    assert nd<=bound
print('sum of n_d over fully live d:',tot,' sum of their terms: %.1f'%float(totb), ' 2^26*U(26) = %.1f'%float(Fr(T.rows['26']['U_E'])*2**26))

# Referee: recount of decorations named in the text (rb.py; counts over all signings by meeting two halves).
from fractions import Fraction as Fr
from rb import new_count, cells
import math
def share(D,d):
    Nex,Nnew,par=new_count(D,d); r=len(D)
    return Fr(Nnew,2**r), ('other' if par!=r%2 else 'same') if Nex else '-'
def ff(p,q): return Fr(1,2**(p-2))*Fr(1,2**(q-2))
print("Z_35 thirteen:",share([0,3,5,7,8,12,13,14,18,19,21,23,26],35), "f/8 =",ff(5,7)/8)
print("Z_35 (author's run):",share([30,10,25,5,20,1,21,22,7,8,28,29,14],35))
print("Z_55:",share([12,2,47,37,17,7,52,42,32,5,11,16,33,38,44,49],55),"f/8 =",ff(5,11)/8)
print("Z_77:",share([56,35,14,70,49,63,42,21,29,50,51,72,73,17,18,39,40,61,62,6],77),"f/32 =",ff(7,11)/32)
# the structure blocks (1,2),(p-1,q-2) with single elements, (0,0) on a place between the blocks: equality in Lemma Y+ for every p < q ?
for (p,q) in ((5,7),(5,11),(7,11),(5,13),(7,13),(11,13)):
    g=p*q; ip=pow(q,-1,p); iq=pow(p,-1,q)
    pl=lambda x,y:(x%p*q*ip+y%q*p*iq)%g
    # rows {0}, columns {1,2} form one block; rows 1..p-1, columns 0,3..q-1 the other; occupied: places between the blocks, but for (0,0)
    D=[pl(0,t) for t in range(q) if t not in (1,2) and t!=0]+[pl(s,t) for s in range(1,p) for t in (1,2)]
    sh,par=share(D,g)
    print("Z_%d blocks (1,2),(%d,%d): %d single elements, share %s = %s f_p f_q, parity %s; bound 2^-(min-2) = %s"%(g,p-1,q-2,len(D),sh,sh/ff(p,q),par,Fr(1,2**(min(p,q)-2))))
# omega(p^2 q) attained by B_(p^2 q): zero cell p * family on Z_pq, every other class modulo p one pair
for (p,q) in ((5,7),(7,5)):
    d=p*p*q
    D=[p*q*t for t in range(1,p)]+[p*p*t for t in range(1,q)]+[c for c in range(1,p) for _ in range(2)]
    sh,par=share(D,d)
    print("Z_%d: zero cell %d * family, pairs elsewhere: %d elements, P(new at %d) = %s f_p f_q, parity of the value: %s as the size; cells %d"%(d,p,len(D),d,sh/ff(p,q),par,cells(D,d)))
# decorations printed in the author's outputs: the sum T of Theorem P
def terms(D0,L,p,a,q,b):
    r=len(D0); b1,b2=D0[-2],D0[-1]; L2=math.gcd(L,(b1-b2)%L) if b1!=b2 else L
    Ds=[x%L2 for x in D0[:-1]]; out={}; T=Fr(0); f=ff(p,q)
    for i in range(1,a+1):
        for j in range(1,b+1):
            e=p**i*q**j
            Nex,Nnew,par=new_count(D0,e); A=Fr(Nnew,2**r) if par!=r%2 else Fr(0)
            B=Fr(0)
            if L2%e==0:
                Nex2,Nnew2,par2=new_count(Ds,e); B=Fr(Nnew2,2**(r-1)) if par2==(r-1)%2 else Fr(0)
            out[e]=(str(A/f),str(B/f)); T+=A+B/2
    return str(T/f),out,L2
print("175, author's largest T with rank 2 (seed 21):",terms([50,100,150,25,75,125,105,35,140,70,126,56,161,91,21,77,7,112,42,147,28,133,63,168,98,84,84],175,5,2,7,1), " 1001/8192 claimed")
print("245, author's (seed 22):",terms([196,147,98,49,105,210,70,175,140,85,85,205,205,10,10,25,25,145,145,160,160,35,35],245,7,2,5,1)," 3/128 claimed")
print("1225, author's:",terms([560,595,455,375,400,425,975,1000,675,966,966,287,287,903,903,154,154,315,315],1225,5,2,7,2)," 3/32 claimed")
# the family of Proposition B on Z_1225-level: D* = family at 35, D0 = D* plus a copy: T = 1/2 ?
fam=[7*t for t in range(1,5)]+[5*t for t in range(1,7)]
print("family on Z_35 with b_2 a copy of b_1:",terms(fam+[fam[0]],35,5,1,7,1))

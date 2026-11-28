from fractions import Fraction as Fr
def primes(n):
    return [p for p in range(3,n) if all(p%q for q in range(2,int(p**.5)+1))]
P=primes(80)
f=lambda p: Fr(1,2**(p-2))
def tot(Q, twoplus, gmax=121):
    # sum over patterns on Q of 2^-(G-1) prod f_p ; G = max(1+(j-1)(p-1))
    def F(g):
        if g<1: return Fr(0)
        pr=Fr(1); single=Fr(0)
        for p in Q:
            J=1+(g-1)//(p-1)
            pr*=1+J*f(p); single+=J*f(p)
        return pr-1-(single if twoplus else 0)
    s=Fr(0); prev=Fr(0)
    for g in range(1,gmax+1,2):
        cur=F(g); s+=Fr(1,2**(g-1))*(cur-prev); prev=cur
    return s
Q0=[p for p in P if p>=5]
A5=sum(f(p) for p in Q0)
C0=tot(Q0,True); S0=tot(Q0,False); Call=tot(P,True); allp=tot(P,False)
H=sum(Fr(1,2)*Fr(1,4**(p-2))/(2**(p-1)-1) for p in Q0)
corrS=Fr(1,2)*sum(f(p)*f(q) for i,p in enumerate(Q0) for q in Q0[i+1:])
pr=Fr(1)
for p in Q0: pr*=1+f(p)
corrM=Fr(1,4)*(pr-1)
fl=float
print('A5',fl(A5),'C0',fl(C0),'S0',fl(S0),'Call',fl(Call),'all',fl(allp),'H',fl(H),'corrS',fl(corrS),'corrM0',fl(corrM))
print('N',fl(A5+C0))
print('S11',fl(Fr(1,2)+A5+H+C0-corrS))
print('S1n',fl(Fr(3,8)+A5+C0+S0/2))
print('OO',fl(Fr(53,144)+A5+Call))
print('M0',fl(Fr(7,18)+A5+Call-corrM))
print('M2',fl(Fr(7,36)+A5+Call),'E0',fl(Fr(1,4)+A5+Call),'EE',fl(Fr(1,8)+A5+Call))

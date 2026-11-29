"""The class of ten found by hill_x.py on Z_135, checked again: x and where it is flat (exact)."""
import numpy as np
from fractions import Fraction as Fr
from ev import *
Tp=[31,49,55,58,70,82,94,97,103,121]; L1=135; n=len(Tp); S=signings(n); sig=S.sum(axis=1); cols=list(range(n))
tot=np.zeros(1<<n,dtype=bool)
for d in divisors(L1):
    fl=~np.any(Qat(S,cols,Tp,L1,d)!=0,axis=1)
    print('d = %3d: flat %s, of it with sum != 0: %s'%(d,Fr(int(fl.sum()),1<<n),Fr(int((fl&(sig!=0)).sum()),1<<n)))
    if d%3==0: tot|=fl
print('x(T) for the class T = 1 + 3T\' on Z_405 (flat at some d\' with 3 | d\', sum != 0):',Fr(int((tot&(sig!=0)).sum()),1<<n),' residues of T\' mod 3:',sorted(b%3 for b in Tp),' mod 5:',sorted(b%5 for b in Tp),' mod 27:',sorted(b%27 for b in Tp))
T=[1+3*b for b in Tp]; L=405; tot2=np.zeros(1<<n,dtype=bool)
for d in divisors(L):
    if d%9==0: tot2|=~np.any(Qat(S,cols,T,L,d)!=0,axis=1)
print('directly for T on Z_405, d with 9 | d:',Fr(int((tot2&(sig!=0)).sum()),1<<n))

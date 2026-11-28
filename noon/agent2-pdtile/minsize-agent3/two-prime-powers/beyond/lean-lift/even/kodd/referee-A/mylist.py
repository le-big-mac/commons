# Referee A: a plain list of patterns (depth-first over primes and ranks), no product formula.
# Lower bounds for the sums (finite lists), to compare with mysums.py.
from fractions import Fraction as Fr
import sys
PR=[3,5,7,11,13,17,19,23,29,31]
GMAX=int(sys.argv[1]) if len(sys.argv)>1 else 25
tot=Fr(0); no3=Fr(0); c_all=Fr(0); c0=Fr(0); count=0
def rec(i, G, w, nprimes, has3):
    global tot,no3,c_all,c0,count
    if i==len(PR):
        if nprimes==0: return
        count+=1
        om = Fr(1,2**(G-1))*w
        tot+=om
        if not has3: no3+=om
        if nprimes>=2:
            c_all+=om
            if not has3: c0+=om
        return
    p=PR[i]
    rec(i+1,G,w,nprimes,has3)
    j=1
    while 1+(j-1)*(p-1)<=GMAX:
        rec(i+1,max(G,1+(j-1)*(p-1)),w*Fr(1,2**(p-2)),nprimes+1,has3 or p==3)
        j+=1
rec(0,1,Fr(1),0,False)
print("patterns listed:",count," primes<=31, G<=",GMAX)
print("all %.12f  without3 %.12f  twoprimes+ %.12f  twoprimes+ without3 %.12f"%(float(tot),float(no3),float(c_all),float(c0)))

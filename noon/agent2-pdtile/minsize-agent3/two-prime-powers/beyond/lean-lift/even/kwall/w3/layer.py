"""Layer quantities and the table of the recursion (role W3).  Exact fractions throughout.
Inputs read from the texts' own output files (data, parsed; nothing executed):
  quarter/one/table.out   : tbar(m) = c_m + xi(m), W'(m), b(m) for m <= 26
  keven/e1/sums_e1.out    : exact U_1 (first text's weights, rank of 3 at most 1, with the tail)
  keven/e1/sums_small.out : exact U_1* (small layers)
"""
import re, sys
from fractions import Fraction as Fr
from math import comb
E='/home/agent3/lean/lift-check/even/'
def P(n,w): return Fr(comb(n,(n+w)//2),2**n) if (n+w)%2==0 and abs(w)<=n else Fr(0)
def c(n): return P(n,0)
def t1(n1,n2):
    m=min(n1,n2); s=0
    for w in range(2,m+1,2): s+=comb(n1,(n1+w)//2)*comb(n2,(n2+w)//2)
    return Fr(2*s,2**(n1+n2))
# --- quarter/one table
TB={};WP={};BQ={}
for line in open(E+'quarter/one/table.out'):
    mm=re.match(r'\s*m =\s*(\d+)\s+tbar =\s*(\S+)\s+W =\s*(\S+)\s+W\' =\s*(\S+)\s+b =\s*(\S+) =',line)
    if mm:
        m=int(mm.group(1)); TB[m]=Fr(mm.group(2)); WP[m]=Fr(mm.group(4)); BQ[m]=Fr(mm.group(5))
        assert TB[m]+WP[m]==BQ[m]
XI_ALL=Fr(309,8192); WP_INF=Fr(118569,1000000)
import os
XI3=os.environ.get("XI3")=="1"   # the third text's own xi: 1/32 for 6, 8; 309/8192 from 10 on
def xi(n):
    """bound for P(flat at some 3^j, j>=1, sum != 0) for n elements on a power of 3 (quarter/one Theorem B)"""
    if n<=4: return Fr(0)
    if XI3: return Fr(1,32) if n<=8 else XI_ALL
    if n in TB: return TB[n]-c(n)
    return min(XI_ALL,c(n)/2)
def X(n,which):
    """bound for x_n = P(class of n flat at some d with 9|d, sum != 0), every odd modulus"""
    if n<=4: return Fr(0)
    if n==6: return Fr(11,32)-c(6)                      # beta(6) = 11/32, quarter/one
    base = (BQ[n]-c(n)) if n in BQ else xi(n)+WP_INF     # quarter/one Theorem Q:  xi + W'
    if which=='A':                                       # quarter/one only
        if n==8: return min(base, Fr(45,128)-c(8))       # its remark beta(8) <= 45/128
        return base
    if which=='B':                                       # with quarter/three (beta(8)=39/128; Remark 6.1: 83/256, 615/2048)
        if n==8: return Fr(39,128)-c(8)
        if n==10: return min(base, Fr(83,256)-c(10))
        if n==12: return min(base, Fr(615,2048)-c(12))
        return base
    if which=='B0':                                      # quarter/three Theorem 6 only (91/256, 679/2048), beta(8)
        if n==8: return Fr(39,128)-c(8)
        if n==10: return min(base, Fr(91,256)-c(10))
        if n==12: return min(base, Fr(679,2048)-c(12))
        return base
    raise ValueError
def exact_from(fn,key):
    for line in open(E+fn):
        if key in line:
            mm=re.search(r'(\d{20,})/(\d{20,})',line)
            if mm: return Fr(int(mm.group(1)),int(mm.group(2)))
    raise ValueError(key)
U1=exact_from('keven/e1/sums_e1.out','exact U_1')
U1S=exact_from('keven/e1/sums_small.out','exact:')
U12=Fr(811091,10000000)       # combination text: all patterns that are not powers of 3, shape (1b)
U2=U12-U1+Fr(574,10**7)       # rank of 3 at least 2 (with another prime): total minus U_1, the tail allowed twice
KE2=Fr(176773,10**6)          # e2 Theorem 3: outside shape (1b), K_same - 1 < this
K1B=Fr(247776,10**6)          # combination text: shape (1b)
if __name__=='__main__':
    print('U_1  = %.9f'%float(U1)); print('U_1* = %.9f'%float(U1S)); print('U_2 <= %.9f'%float(U2))
    print('  n     c_n          xi(n)        W\'(n)      X_A(n)=b-c        X_B(n)')
    for n in range(2,32,2):
        print('%3d  %-12s %-12s %-10s %-22s %-14s'%(n,c(n),xi(n),WP.get(n,'0.118569' if n>26 else '-'),'%s = %.6f'%(X(n,'A'),float(X(n,'A'))),'%s = %.6f'%(X(n,'B'),float(X(n,'B')))))

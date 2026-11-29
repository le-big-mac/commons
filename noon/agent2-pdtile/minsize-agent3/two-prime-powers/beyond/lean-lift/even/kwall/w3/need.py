"""What W1 has to supply, given W2's target (u_A <= U for all even layers): the pairs that do not pass with what is
proved, and the room.  Exact fractions.   usage: need.py U N"""
import sys
from fractions import Fraction as Fr
from layer import *
U=Fr(sys.argv[1]); N=int(sys.argv[2]); A6=Fr(1,6)
kp=Fr(4,3)*(Fr(1,8)+U1S)          # the fixed point of pairs
def Phi(n1,n2):
    c1,c2,y1,y2=c(n1),c(n2),xi(n1),xi(n2); h1,h2=min(Fr(1,4),c1),min(Fr(1,4),c2)
    return t1(n1,n2)+A6*(c1*c2+y1*y2)+(1+A6)*(max(h1*y2+y1*c2,c1*y2+y1*h2)+y1*y2)
print('U = %.7f for layers above four; fixed point of pairs kappa_p = %.6f; inputs B for x_n'%(float(U),float(kp)))
print('pairs (n1 <= n2 <= %d) with min(R(kappa_p), P) > kappa_p:'%N)
print(' pair        t1        c1c2      g proved  g allowed   R(kappa_p)  P        x allowed (both classes of ten or more scaled alike: s)')
cnt=0; smin=None
for n1 in range(2,N+1,2):
    for n2 in range(n1,N+1,2):
        Uu=min(U,U1S) if n2<=4 else U
        c1,c2=c(n1),c(n2); x1,x2=X(n1,'B'),X(n2,'B'); tt=t1(n1,n2)
        g=x1*c2+c1*x2+x1*x2; R=tt+Uu+c1*c2*kp+g*(1+kp); Pv=Phi(n1,n2)+Uu+U2
        gmax=(kp*(1-c1*c2)-tt-Uu)/(1+kp)
        if min(R,Pv)>kp:
            cnt+=1
            # largest s in [0,1] such that scaling x_n (n >= 10) by s passes route R
            lo,hi=Fr(0),Fr(1)
            for _ in range(40):
                s=(lo+hi)/2; a=x1*s if n1>=10 else x1; b=x2*s if n2>=10 else x2
                if a*c2+c1*b+a*b<=gmax: lo=s
                else: hi=s
            smin=lo if smin is None else min(smin,lo)
            print(' (%2d,%2d)   %.6f  %.6f  %.6f  %.6f    %.6f   %.6f  s = %.4f  -> x_%d <= %.5f = %.3f c%s'%(n1,n2,float(tt),float(c1*c2),float(g),float(gmax),float(R),float(Pv),float(lo),n2,float(lo*x2),float(lo*x2/c2),'' if n1<10 else ', x_%d <= %.5f = %.3f c'%(n1,float(lo*x1),float(lo*x1/c1))))
print('number of such pairs: %d;  least s: %s'%(cnt,'-' if smin is None else '%.4f'%float(smin)))
# the largest h such that x_n <= h c_n (n >= 10), x_6, x_8 <= 1/32 lets every pair pass by route R alone or P
def passes(h):
    for n1 in range(2,N+1,2):
        for n2 in range(n1,N+1,2):
            Uu=min(U,U1S) if n2<=4 else U
            c1,c2=c(n1),c(n2); tt=t1(n1,n2)
            x1=Fr(0) if n1<=4 else (Fr(1,32) if n1<=8 else h*c1); x2=Fr(0) if n2<=4 else (Fr(1,32) if n2<=8 else h*c2)
            g=x1*c2+c1*x2+x1*x2
            if min(tt+Uu+c1*c2*kp+g*(1+kp),Phi(n1,n2)+Uu+U2)>kp: return False,(n1,n2)
    return True,None
lo,hi=Fr(0),Fr(1)
for _ in range(30):
    h=(lo+hi)/2
    if passes(h)[0]: lo=h
    else: hi=h
print('largest h with every pair up to %d passing when x_n <= h c_n for n >= 10 (x_6, x_8 <= 1/32): %.5f; first failure above it at %s'%(N,float(lo),passes(hi)[1]))

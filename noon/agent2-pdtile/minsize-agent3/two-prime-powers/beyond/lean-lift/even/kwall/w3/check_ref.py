"""After the referee's report: the fixed point of the row (10,10), what table2.py held and printed, and the two
rows of route P with one allowance (the referee's optional point).  Exact fractions."""
from fractions import Fraction as Fr
from layer import *
def Phi(n1,n2):
    A6=Fr(1,6); c1,c2,y1,y2=c(n1),c(n2),xi(n1),xi(n2); h1,h2=min(Fr(1,4),c1),min(Fr(1,4),c2)
    return t1(n1,n2)+A6*(c1*c2+y1*y2)+(1+A6)*(max(h1*y2+y1*c2,c1*y2+y1*h2)+y1*y2)
n=10; cc=c(n)*c(n); x=X(n,'B'); g=2*x*c(n)+x*x; t=t1(n,n)
fp=(t+U1+g)/(1-cc-g)
print('row (10,10): exact fixed point of route R = %.18f'%float(fp), ' = ', '%d.%015d'%(fp.numerator//fp.denominator, (fp.numerator*10**15//fp.denominator)%10**15))
kap=Fr(int(fp*10**12)+1,10**12); print('rounded up at the twelfth place (what table2.py held): %s = %.12f;  printed with %%.9f: %.9f'%(kap,float(kap),float(kap)))
for k in (Fr(226173266,10**9),Fr(226173267,10**9)):
    R=t+U1+cc*k+g*(1+k); print('kappa = %s: R(kappa) - kappa = %.3e ; P = %.6f'%(float(k),float(R-k),float(Phi(n,n)+U1+U2)))
# with U_1 rounded up to 0.042208
fp2=(t+Fr(42208,10**6)+g)/(1-cc-g); print('with U = 0.042208: fixed point %.9f'%float(fp2))
# route P with one allowance: Phi + 0.0811091, for the rows named in Theorem 1 (i)
for a,b in ((6,14),(10,14),(10,10),(8,14),(6,10),(2,10)):
    print('(%d,%d): Phi + U_1 + U_2 = %.6f ; Phi + 0.0811091 = %.6f'%(a,b,float(Phi(a,b)+U1+U2),float(Phi(a,b)+U12)))
print('U_1 + U_2 - 0.0811091 = %.7f'%float(U1+U2-U12))

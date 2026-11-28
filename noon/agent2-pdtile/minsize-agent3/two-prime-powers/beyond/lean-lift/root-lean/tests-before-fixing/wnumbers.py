from fractions import Fraction as F
def primes(a,b): return [p for p in range(a,b) if p>1 and all(p%q for q in range(2,int(p**0.5)+1))]
def a(u):
    r=1
    for p in primes(3,2*u+2): r*=1+u//((p-1)//2)
    return r
def w(u): return F(2*u+5, 2*4**u)   # weight of a t with mu t = 2u : (mu+5)/2^(mu+1)
Ww=lambda U: sum((a(u+1)-a(u))*w(u+1) for u in range(U))
for U in (1,2,3,5,19): print("Ww(%d) ="%U, Ww(U), "=", float(Ww(U)))
Fk=lambda u: (F(5*u,2)+15)*F(5,7)**u
print("F(19) =", float(Fk(19)), " Ww(19)+F(19) =", float(Ww(19)+Fk(19)), " < 5:", Ww(19)+Fk(19)<5)
# check the telescoping identity F(u-1)-F(u) = (2u+5)/2 (5/7)^u
print(all(Fk(u-1)-Fk(u)==F(2*u+5,2)*F(5,7)**u for u in range(1,60)))
# weights decreasing
print(all(w(u+1)<w(u) for u in range(1,200)))

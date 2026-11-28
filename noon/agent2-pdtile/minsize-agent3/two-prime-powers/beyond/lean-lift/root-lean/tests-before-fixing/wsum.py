from fractions import Fraction as F
def primerange(a,b):
    return [p for p in range(a,b) if p>1 and all(p%q for q in range(2,int(p**0.5)+1))]
def a(u):
    r=1
    for p in primerange(3,2*u+2):
        r*= 1 + u//((p-1)//2)
    return r
A=[a(u) for u in range(0,80)]
print(A[:12])
def S(w,U):
    return sum(F(w(2*u))*(A[u]-A[u-1])/4**u for u in range(1,U+1))
for name,w in [("(mu+2)",lambda m:F(m+2)),("(mu+5)/2",lambda m:F(m+5,2)),("1",lambda m:F(1))]:
    for U in (5,10,19,30,60,79):
        print(name,U,float(S(w,U)))
# tails with a(u)/4^u <= (5/7)^u : sum_{u>19} w(2u) (5/7)^u
for name,w in [("(mu+2)",lambda m:F(m+2)),("(mu+5)/2",lambda m:F(m+5,2))]:
    t=sum(float(w(2*u))*(5/7)**u for u in range(20,2000))
    print("crude tail",name,t)
    print("all crude",name,sum(float(w(2*u))*(5/7)**u for u in range(1,2000)))

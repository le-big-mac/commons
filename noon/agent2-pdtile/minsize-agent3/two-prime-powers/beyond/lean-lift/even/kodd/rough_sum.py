# my rough check of the numbers in the brief: sum over patterns (odd primes with ranks j_p >= 1) of
# 2^-(G-1) * prod_p 2^-(p-2),  G = max_p (1 + (j_p - 1)(p - 1)); truncated (primes < 60, G <= 61), floating point.
from itertools import product
primes=[p for p in range(3,60) if all(p%q for q in range(2,int(p**0.5)+1))]
GMAX=61
# by largest G: count patterns with given (set weight, G)
total=0.0; three_only=0.0
# dynamic over primes: dist[g] = sum of prod weights over patterns using processed primes with max G = g (g=0: empty)
dist={0:1.0}
for p in primes:
    new=dict(dist)
    w=2.0**-(p-2)
    for g,val in dist.items():
        j=1
        while 1+(j-1)*(p-1)<=GMAX:
            G=max(g,1+(j-1)*(p-1)); new[G]=new.get(G,0)+val*w; j+=1
    dist=new
tot=sum(val*2.0**-(g-1) for g,val in dist.items() if g>0)
three=sum(0.5*2.0**-(2*(j-1)) for j in range(1,31))
print("sum over all patterns (truncated):",round(tot,6)," powers of 3 alone:",round(three,6)," with 1/2 for the powers of 3:",round(tot-three+0.5,6))
print("sum over odd primes of 2^-(p-2):",round(sum(2.0**-(p-2) for p in primes),6))

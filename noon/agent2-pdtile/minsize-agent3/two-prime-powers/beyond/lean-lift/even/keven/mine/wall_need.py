"""What a recursion through a first layer of sizes (n1, n2), both even, would need, if E1's general form of its
Theorem A (a) is used with crude independence:
  K_same(D) - 1 <= t1 + U + P(Z)*(S-1) + P(G)*S,
  t1 = sum_{w != 0} P_n1(w) P_n2(w)   (the level 3),
  Z = both layers flat at a common d with 9 | d and both sums 0:  P(Z) <= c_n1 * c_n2,
  G = both flat at a common d with 9 | d, not both sums 0:        P(G) <= x1*c2 + c1*x2 + x1*x2,
  x_n = a bound for P(a layer of n elements is flat at some d with 9 | d and its sum is not 0).
With S - 1 = (4/3)(1/8 + U) (the fixed point for pairs) and U = 0.018323 (E1's constant, ASSUMED to hold for all
even layers, which E1 proves only for small ones): the largest x (taken equal for both layers) for which the
right side is at most S - 1.  Exact fractions for t1 and c; x solved from the quadratic.  Mine, unread."""
from fractions import Fraction as Fr
from math import comb, sqrt
U=Fr(18323,1000000); S1=Fr(4,3)*(Fr(1,8)+U); S=1+S1
def P(n,w): return Fr(comb(n,(n+w)//2),2**n) if (n+w)%2==0 and abs(w)<=n else Fr(0)
def c(n): return P(n,0)
Wp={6:Fr(1,32),8:Fr(1,32),10:Fr(19,256),12:Fr(165,2048),14:Fr(367,4096),16:Fr(119,1024),18:Fr(961,8192),20:Fr(3869,32768),22:Fr(3877,32768),24:Fr(7763,65536),26:Fr(248587,2097152)}
print('S - 1 = %.6f'%float(S1))
print(' n1  n2      t1      c1*c2   room for P(G)*S   largest x    table W\'(max n)   passes with W\'?')
for n1,n2 in [(2,2),(2,4),(4,4),(2,6),(4,6),(6,6),(2,8),(6,8),(8,8),(2,10),(6,10),(10,10),(12,12),(2,14),(14,14),(16,16),(2,20),(20,20),(26,26)]:
    t1=sum(P(n1,w)*P(n2,w) for w in range(-min(n1,n2),min(n1,n2)+1) if w!=0)
    cc=c(n1)*c(n2)
    room=S1-t1-U-cc*S1
    # x1 = x2 = x unless a layer has 2 or 4 elements (x = 0 there)
    a1=0 if n1<=4 else 1; a2=0 if n2<=4 else 1
    A=a1*a2; B=float(a1*c(n2)+a2*c(n1)); R=float(room)/float(S)
    if a1+a2==0: x=None
    elif A==0: x=R/B
    else: x=(-B+sqrt(B*B+4*R))/2
    w=max(Wp.get(n1,0),Wp.get(n2,0))
    ok='' if x is None else ('yes' if float(w)<=x else 'NO')
    print('%3d %3d   %.6f  %.6f   %+.6f        %s     %s      %s'%(n1,n2,float(t1),float(cc),float(room),'   -   ' if x is None else '%.5f'%x, '   -   ' if not w else '%.5f'%float(w), ok))

# Referee, second look: (a) quotes of the report in the changed text, word for word; (b) the two decorations of the remark;
# (c) the number of families of graph components (unordered) against the author's new t_graph2 lines;
# (d) the decoration of the new paragraph "Equality" of 2.1 (one row s_1 != 0 and the columns 0, t_1 in one component), also on pairs
#     that the author did not recount.
import sys, re, math
from fractions import Fraction as Fr
from rb import new_count
text=open('/home/agent3/lean/lift-check/even/kodd2/b/result.md').read().split('\n')
rep=open('/home/agent3/lean/lift-check/even/kodd2/report-referee-b.md').read()
replines=set(l.rstrip() for l in rep.split('\n'))
# (a) quoted lines: the head (before "## 1.") and section 8
def section(start_pat,end_pat):
    out=[]; on=False
    for l in text:
        if re.match(start_pat,l): on=True
        elif on and re.match(end_pat,l): break
        if on: out.append(l)
    return out
head=[]
for l in text:
    if l.startswith('## 1.'): break
    head.append(l)
sec8=section(r'^## 8\.',r'^## 9\.')
for name,sec in (('head',head),('section 8',sec8)):
    q=[l for l in sec if l.startswith('> ')]
    miss=[l for l in q if l[2:].rstrip() not in replines and l[2:].strip()!='']
    print("%s: %d quoted lines, %d not found word for word as a line of the report"%(name,len(q),len(miss)))
    for l in miss: print("   NOT A LINE OF THE REPORT:",l[:160])
verdict='I found no gap, no wrong step, no wrong constant and no counterexample. Four small changes are required, to wording, one digit and one credit; none touches a statement, a proof step or a constant.'
print("verdict sentence in the head:",any(verdict in l for l in head),"; in the report:",verdict in rep)
# (b) the two decorations
f=Fr(1,8)*Fr(1,32)
for L,deep,D0 in ((245,245,[150,70,175,196,100,210,200,70,55,5,147,50,49,100,105,200,98,200,35,100,140,140]),(175,175,[77,77,0,150,0,100,25,50,75,126,125,154,77,28,28])):
    r=len(D0); b1,b2=D0[-2],D0[-1]; L2=math.gcd(L,(b1-b2)%L) if b1!=b2 else L
    Ds=[x%L2 for x in D0[:-1]]
    exo=new_count(D0,deep)[0]; exs=new_count(Ds,deep)[0]
    Nex,Nnew,par=new_count(Ds,35)
    B=Fr(Nnew,2**(r-1)) if par==(r-1)%2 else Fr(0)
    Nex0,Nnew0,par0=new_count(D0,35)
    A=Fr(Nnew0,2**r) if par0!=r%2 else Fr(0)
    print("Z_%d: b_1 = %d, b_2 = %d (the last two), L'' = %d; signings with a value at %d: D0 %d, D* %d; B_35 = %s f_5 f_7; A_35 = %s f_5 f_7"%(L,b1,b2,L2,deep,exo,exs,B/f,A/f))
# (c) unordered families of graph components
def parts(total,k):
    if k==0:
        if total==0: yield ()
        return
    for first in range(1,total-(k-1)+1):
        for rest in parts(total-first,k-1): yield (first,)+rest
for (p,q) in ((5,5),(5,7),(7,7),(5,11),(7,11),(5,13)):
    keys=set()
    for n in range(0,min(p,q)+1):
        for x in range(0,p-n+1):
            for y in range(0,q-n+1):
                if n+x<2 or n+y<2: continue
                if n==0:
                    if x==p and y==q: keys.add(((),x,y))
                    continue
                for rows in parts(p-x,n):
                    for cols in parts(q-y,n):
                        keys.add((tuple(sorted(zip(rows,cols))),x,y))
    dl=sorted(set((p-1)*(q-1)+3-(sum(a*b for a,b in k[0])+len(k[0])+k[1]+k[2]) for k in keys))[:4]
    print("p, q = %d, %d: %d families of graph components (unordered); least deficits %s"%(p,q,len(keys),dl))
# (d) the decoration of "Equality": K_1 = row s_1 (not 0) with the columns 0 and t_1; one element at every pair between K_1 and K_2 but (0,0)
for (p,q,s1,t1) in ((5,7,1,1),(5,7,3,4),(5,17,2,5),(7,17,1,1),(11,17,4,9),(7,19,6,3)):
    g=p*q; ip=pow(q,-1,p); iq=pow(p,-1,q)
    pl=lambda x,y:(x%p*q*ip+y%q*p*iq)%g
    D=[pl(s1,t) for t in range(q) if t not in (0,t1)]+[pl(s,t) for s in range(p) if s!=s1 for t in (0,t1) if (s,t)!=(0,0)]
    Nex,Nnew,par=new_count(D,g); r=len(D)
    fpq=Fr(1,2**(p-2))*Fr(1,2**(q-2))
    print("Z_%d, s_1 = %d, t_1 = %d: %d elements (2p + q - 5 = %d); signings with a new value at pq: %d; parity %s; share %s f_p f_q; bound 2^-(p-2) = %s"%(g,s1,t1,r,2*p+q-5,Nnew,'other' if par!=r%2 else 'same',Fr(Nnew,2**r)/fpq,Fr(1,2**(p-2))))

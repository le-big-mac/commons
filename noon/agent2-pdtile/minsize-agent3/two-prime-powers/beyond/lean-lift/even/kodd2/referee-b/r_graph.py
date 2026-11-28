# Referee: the counting step (a) of Lemma Y+ by listing all families of blocks.
# A family: n blocks (rho_i >= 1, gamma_i >= 1), x single rows, y single columns; sum of rows = p, of columns = q;
# n + x >= 2 and n + y >= 2.  Phi = sum rho_i gamma_i + (n + x + y).  delta = (p-1)(q-1) + 3 - Phi.
import sys
def parts(total,k,least=1):
    # multisets? no: ordered compositions are not needed; list partitions of `total` into k parts >= least, as sorted tuples
    if k==0:
        if total==0: yield ()
        return
    for first in range(least,total-least*(k-1)+1):
        for rest in parts(total-first,k-1,least): yield (first,)+rest
def families(p,q):
    for n in range(0,min(p,q)+1):
        for x in range(0,p-n+1):
            for y in range(0,q-n+1):
                if n+x<2 or n+y<2: continue
                if n==0:
                    if x==p and y==q: yield (),x,y
                    continue
                for rows in parts(p-x,n):          # ordered compositions of rows
                    for cols in parts(q-y,n):      # ordered compositions of columns (pairs up with rows)
                        yield tuple(zip(rows,cols)),x,y
for (p,q) in ((5,7),(7,5),(5,11),(7,11),(5,13),(7,13),(11,13),(5,5),(7,7),(5,17),(11,7)):
    cnt=0; best={}; bad=0
    for blocks,x,y in families(p,q):
        cnt+=1
        Phi=sum(r*c for r,c in blocks)+len(blocks)+x+y
        delta=(p-1)*(q-1)+3-Phi
        key=(tuple(sorted(blocks)),x,y)
        isI=(x==0 and y==0 and sorted(blocks)==sorted([(1,1),(p-1,q-1)]))
        isII=(x==1 and y==1 and sorted(blocks)==[(p-1,q-1)])
        if delta<0: bad+=1
        if delta==0 and not (isI or isII): bad+=1; print("  delta 0 at",key)
        if (isI or isII) and delta!=0: bad+=1
        if not (isI or isII) and delta<min(p,q)-2: bad+=1; print("  small delta",delta,"at",key)
        if not (isI or isII): best.setdefault(delta,set()).add(key)
    ds=sorted(best)[:3]
    print("p,q=%d,%d: %d families (ordered); failures of (a): %d; least deficits outside (I),(II): %s; min(p,q)-2 = %d; families at the least: %s"%(p,q,cnt,bad,ds,min(p,q)-2,sorted(best[ds[0]])[:4]))

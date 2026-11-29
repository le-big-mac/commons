# Referee: exhaustive runs in slices (every multiset of r elements on Z_(p^a), one from each orbit of the units; slice s of S by the counter of multisets).
import sys
argv=sys.argv[:]; sys.argv=['x','none']
import kdec, itertools
p,a,r,S,s=map(int,argv[1:6]); L=p**a; st=kdec.newst(); orbits=0; allc=0; mine=0
units=[u for u in range(1,L) if u%p]
for combo in itertools.combinations_with_replacement(range(L),r):
    allc+=1
    if allc%S!=s: continue
    mine+=1
    canon=True
    for u in units[1:]:
        if tuple(sorted((x*u)%L for x in combo))<combo: canon=False; break
    if not canon: continue
    mult={}
    for x in combo: mult[x]=mult.get(x,0)+1
    orbits+=1; kdec.check(p,a,mult,st,'exh')
print('exhaustive p',p,'a',a,'size',r,'slice',s,'of',S,'multisets in all',allc,'in this slice',mine,'least of their orbit (computed)',orbits)
print('  fails K_same/K_other/Psi:',st['failK'],st['failO'],st['failPsi'],' Psi=1 (computed ones):',st['psi1'])
print('  largest K_same',st['maxK'][0],st['maxK'][2],'largest K_other',st['maxO'][0],' largest Psi below 1',st['maxPsi<1'][0],st['maxPsi<1'][2])

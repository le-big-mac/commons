import json
mine=json.load(open('mynum-10-200.json')); rows=mine['rows']
out={}
for m in range(10,202,2):
    for g in rows[str(m)]['groups']:
        if int(g['directE'])>0 and (g['p'],g['j']) not in out: out[(g['p'],g['j'])]=m
print('least even m (10..200) with Direct(p,j,m) > 0, rank 1:', sorted((k[0],v) for k,v in out.items() if k[1]==1))
assert all(v==max(2*k[0],10) for k,v in out.items() if k[1]==1)
print('ASSERTED: for the primes 5 to 31 at rank 1 it is 2p (10 for p = 5, where my range begins)')
print('rank 2:', sorted((k[0],v) for k,v in out.items() if k[1]==2))

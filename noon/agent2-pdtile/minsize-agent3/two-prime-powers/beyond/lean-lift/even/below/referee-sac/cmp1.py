# compare my numbers (mynum-10-200.json) with the author's np-star.tsv and sanum-10-200.json
import json
from fractions import Fraction as Fr
from math import comb
mine=json.load(open('mynum-10-200.json')); K=mine['K']; rows=mine['rows']
auth={r['m']:r for r in json.load(open('../sa/sanum-10-200.json'))}
tsv={}
lines=open('../sa/np-star.tsv').read().rstrip('\n').split('\n')
hdr=lines[0].split('\t')
for ln in lines[1:]:
    f=ln.split('\t'); tsv[int(f[0])]=dict(zip(hdr,f))
D=1<<K
def fl(s): return float(Fr(int(s),D))
def close(a,b,tol=1e-11): return abs(a-b)<=tol*max(abs(a),abs(b),1e-300)
nd=0; ncmp=0; first_noA6_diff=None; maxratio=(0,None)
for m in range(10,202,2):
    r=rows[str(m)]; a=auth[m]; t=tsv[m]
    G={(g['p'],g['j']):g for g in r['groups']}
    U=Fr(r['U_E'])
    checks=[]
    checks.append(('NP* tsv', int(t['NP*(m)']), r['NP_E'], int(t['NP*(m)'])==r['NP_E']))
    checks.append(('NP* json', a['npstar'], r['NP_E'], a['npstar']==r['NP_E']))
    checks.append(('noA6 tsv', int(t['without Lemma A6: NP*']), r['NP_E_noA6'], int(t['without Lemma A6: NP*'])==r['NP_E_noA6']))
    g5=G[(5,1)]
    checks.append(('g5', a['g5'], fl(g5['groupE']), close(a['g5'], fl(g5['groupE']))))
    checks.append(('g5branch', a['g5branch'], g5['branchE'], a['g5branch']==g5['branchE']))
    checks.append(('g5direct', a['g5direct'], fl(g5['directE']), close(a['g5direct'], fl(g5['directE']))))
    wk,wc=g5['whereE']
    checks.append(('g5dk', a['g5dk'], wk, a['g5dk']==wk))
    checks.append(('g5case', a['g5case'], wc, (a['g5case']=='even cells')==(wc=='V')))
    checks.append(('g5sC', a['g5sC'], fl(g5['sumTC']), close(a['g5sC'], fl(g5['sumTC']))))
    checks.append(('g5sJ', a['g5sJ'], fl(g5['sumTJ']), close(a['g5sJ'], fl(g5['sumTJ']))))
    att57=[x for x in g5['att'] if x[0]==7 and x[1]==1]
    if att57:
        checks.append(('t57C', a['t57C'][0], fl(att57[0][3]), close(a['t57C'][0], fl(att57[0][3]))))
        checks.append(('t57J', a['t57J'][0], fl(att57[0][4]), close(a['t57J'][0], fl(att57[0][4]))))
    g25=fl(G[(5,2)]['groupE']) if (5,2) in G else 0.0
    g7=fl(G[(7,1)]['groupE']) if (7,1) in G else 0.0
    checks.append(('g25', a['g25'], g25, close(a['g25'], g25)))
    checks.append(('g7', a['g7'], g7, close(a['g7'], g7)))
    oth=sum(int(g['groupE']) for k,g in G.items() if k not in ((5,1),(5,2),(7,1)))
    checks.append(('others', a['others'], fl(oth), close(a['others'], fl(oth))))
    checks.append(('s3', a['s3'], fl(r['three']), close(a['s3'], fl(r['three']))))
    checks.append(('tail', a['tail'], float(Fr(r['tail'])), close(a['tail'], float(Fr(r['tail'])))))
    checks.append(('total', a['total'], float(U), close(a['total'], float(U))))
    # tsv decimals
    def tchk(name, col, val, dig):
        s=t[col]; ok=(('%.*f'%(dig,val))==s)
        checks.append((name+' tsv', s, '%.*f'%(dig,val), ok))
    NP=r['NP_E']
    tchk('share 2^m','share of 2^m', NP/2**m, 6)
    tchk('share C','share of C(m,m/2)', NP/comb(m,m//2), 5)
    J=2*((46355*2**(m-1))//10**7)
    tchk('of J','of J even number', float(Fr(NP,J)), 4)
    tchk('of S1a','of 0.0034766*2^m', float(Fr(NP)/(Fr(34766,10**7)*2**m)), 4)
    tchk('of S1b','of 0.035*C', float(Fr(NP)/(Fr(35,1000)*comb(m,m//2))), 4)
    tchk('g5','group (5,1)', fl(g5['groupE']), 6)
    tchk('direct','Direct(5,1)', fl(g5['directE']), 6)
    tchk('sC','sum T_C att (5,1)', fl(g5['sumTC']), 6)
    tchk('sJ','sum T_J att (5,1)', fl(g5['sumTJ']), 6)
    tchk('g25','group (5,2)', g25, 6)
    tchk('g7','group (7,1)', g7, 6)
    tchk('others','other groups', fl(oth), 7)
    tchk('three','three primes', fl(r['three']), 7)
    tchk('tail','tail', float(Fr(r['tail'])), 7)
    checks.append(('branch tsv', t['branch'], g5['branchE'], t['branch']==g5['branchE']))
    for c in checks:
        ncmp+=1
        if not c[3]:
            nd+=1; print('DIFF m=%d'%m, c[:3])
    if r['NP_E_noA6']!=r['NP_E'] and first_noA6_diff is None: first_noA6_diff=m
    if m>=26:
        q=Fr(r['NP_E_noA6'],r['NP_E'])
        if q>maxratio[0]: maxratio=(q,m)
print('comparisons made:',ncmp,' differences:',nd)
print('first m with NP*(without A6) != NP*:',first_noA6_diff,'; largest quotient without/with for m>=26: %.4f at m=%d'%(float(maxratio[0]),maxratio[1]))

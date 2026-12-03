# Theorem B's claims and the printed numbers of parts 0, 9 and Remark A9, from my own numbers (mynum-10-200.json)
import json,re
from fractions import Fraction as Fr
from math import comb
mine=json.load(open('mynum-10-200.json')); K=mine['K']; rows=mine['rows']; D=1<<K
NP={m:rows[str(m)]['NP_E'] for m in range(10,202,2)}
NPS={m:rows[str(m)]['NP_S'] for m in range(10,202,2)}
NPo={m:rows[str(m)]['NP_E_noA6'] for m in range(10,202,2)}
U={m:Fr(rows[str(m)]['U_E']) for m in range(10,202,2)}
assert NP[26]==145308 and NP[40]==1747025862; print('ASSERTED: NP*(26) = 145308, NP*(40) = 1747025862')
assert all(NP[m]%2==0 for m in NP); print('ASSERTED: NP*(m) even, every even m 10..200')
assert all(NP[m]==2*((U[m]*2**(m-1)).numerator//(U[m]*2**(m-1)).denominator) for m in NP)
a=Fr(34766,10**7); b=Fr(35,1000)
def need(m): return min(a*2**m, b*comb(m,m//2))
for name,T in (('NP* (exact X_5)',NP),('NP* with the sum of maxima for 5 too',NPS),('NP* without Lemma A6',NPo)):
    ok=all(Fr(T[m])<need(m) for m in range(26,202,2))
    q=max((Fr(T[m])/need(m),m) for m in range(26,202,2))
    print('%s < min(0.0034766*2^m, 0.035*C(m,m/2)) for every even m 26..200: %s ; largest quotient %.4f at m=%d'%(name,ok,float(q[0]),q[1]))
    if T is NP: assert ok
print('below 26: NP*(m)/need(m):',[(m,round(float(Fr(NP[m])/need(m)),4)) for m in range(10,26,2)])
sw=[m for m in range(26,202,2) if b*comb(m,m//2)<a*2**m]; print('the smaller is 0.035*C(m,m/2) for m in',sw[0],'..',sw[-1],' count',len(sw),'of',len(range(66,202,2)),'(66..200)')
print('quotients to the smaller, m>=66: min %.4f max %.4f'%(min(float(Fr(NP[m])/need(m)) for m in range(66,202,2)),max(float(Fr(NP[m])/need(m)) for m in range(66,202,2))))
sc=[(Fr(NP[m],comb(m,m//2)),m) for m in range(26,202,2)]
print('share of C(m,m/2), m=26..200: min %.5f at %d, max %.5f at %d'%(float(min(sc)[0]),min(sc)[1],float(max(sc)[0]),max(sc)[1]))
# the search's counts
best=json.load(open('../search/best.json'))
cnt={}
for k,v in best.items(): cnt[v['m']]=max(cnt.get(v['m'],0),v['count'])
print('search counts (largest of the families):',sorted(cnt.items()))
for m,c in sorted(cnt.items()):
    assert NP[m]>=c
print('ASSERTED: NP*(m) >= every count of best.json; quotients:',[(m,'%.4f'%float(Fr(NP[m],c))) for m,c in sorted(cnt.items()) if m>=26])
allc={}
for k,v in best.items(): allc.setdefault(v['m'],set()).add(v['count'])
print('m with two different counts in best.json:',{m:sorted(s) for m,s in allc.items() if len(s)>1})
ex=dict(zip(range(10,26,2),[2,8,34,136,544,2178,8206,30928]))
for r,v in ex.items(): assert NP[r]>=v
print('ASSERTED: NP*(r) >= exact NP(r), r=10..24; quotients:',[(r,'%.3f'%float(Fr(NP[r],v))) for r,v in ex.items()])
# shares of the groups
def shares(m):
    r=rows[str(m)]; G={(g['p'],g['j']):g for g in r['groups']}
    u=U[m]
    g5=Fr(int(G[(5,1)]['groupE']),D); d5=Fr(int(G[(5,1)]['directE']),D)
    g25=Fr(int(G[(5,2)]['groupE']),D) if (5,2) in G else Fr(0); g7=Fr(int(G[(7,1)]['groupE']),D) if (7,1) in G else Fr(0)
    rest=u-g5-g25-g7
    return [float(100*x/u) for x in (g5,g25,g7,rest)], float(100*d5/u), G[(5,1)]['branchE'], float(100*Fr(r['tail'])/u), G
s26,d26,br,tl,G26=shares(26)
print('m=26: shares group 5, 25, 7, rest: %.1f %.1f %.1f %.1f ; Direct(5,1) alone %.1f ; two-prime under 5: %.1f'%(s26[0],s26[1],s26[2],s26[3],d26,s26[0]-d26))
print('2^26*Direct(5,1,26) =',Fr(int(G26[(5,1)]['directE']),D)*2**26)
tm=[26,28,30,32,34,36,38,40,42,44,46,48,50,52,54,56,58,60,62,64,66,68,70,72,74,76,78,80,90,100,110,120,130,140,150,160,170,180,190,200]
for lab,ms in (('rows of the table of part 9',tm),('every even m 26..200',list(range(26,202,2)))):
    S=[shares(m)[0] for m in ms]
    print(lab,': ranges of the four shares:',['%.2f..%.2f'%(min(s[i] for s in S),max(s[i] for s in S)) for i in range(4)])
print('branch "NS fails" for the group of 5 at m =',[m for m in range(10,202,2) if shares(m)[2]!='NS holds'])
print('tail share at 40: %.2f, at 200: %.2f'%(shares(40)[3],shares(200)[3]))
w=[(m,rows[str(m)]['groups'][0]['whereE']) for m in range(26,202,2)]
print('Direct(5,1,m): maximum at one cell (V, k=1) for m in',[m for m,x in w if x==[1,'V']][0],'..',[m for m,x in w if x==[1,'V']][-1],'; others:',[(m,x) for m,x in w if x!=[1,'V']])
# A9 (2) numbers at 26
r=rows['26']; G=G26
att5=G[(5,1)]['att']
print('at 26, of 2^m: group 25 %.6f ; sum T_J under 5 %.6f ; {5,7} T_J %.6f ; group 7 %.6f ; other groups %.6f ; three %.6f ; U - Direct(5,1) = %.6f'%(
  float(Fr(int(G[(5,2)]['groupE']),D)), float(Fr(int(G[(5,1)]['sumTJ']),D)), float(Fr(int([x for x in att5 if x[0]==7 and x[1]==1][0][4]),D)),
  float(Fr(int(G[(7,1)]['groupE']),D)), float(sum(Fr(int(g['groupE']),D) for k,g in G.items() if k not in((5,1),(5,2),(7,1)))), float(Fr(int(r['three']),D)),
  float(U[26]-Fr(int(G[(5,1)]['directE']),D))))
print('W\'_alpha(1)*c_1 = %.6f'%float(Fr(4097,16777216)/2))
# the printed tables of the text
txt=open('../sa/result.as-returned.md',encoding='utf-8').read().split('\n')
nrow=0; nbad=0
for ln in txt:
    f=[x.strip() for x in ln.split('|')]
    if len(f)>=8 and f[1].isdigit() and f[2].isdigit():
        m=int(f[1]); nrow+=1
        J=2*((46355*2**(m-1))//10**7)
        exp=[str(NP[m]),'%.6f'%(NP[m]/2**m),'%.5f'%float(Fr(NP[m],comb(m,m//2))),'%.4f'%float(Fr(NP[m],J)),'%.4f'%float(Fr(NP[m])/(a*2**m)),'%.4f'%float(Fr(NP[m])/(b*comb(m,m//2)))]
        got=f[2:8]
        if len(f)>=12:
            s,_,brm,_,_=shares(m)
            exp+=['%.1f%% (h)'%s[0] if brm=='NS holds' else '%.1f%%'%s[0],'%.1f%%'%s[1],'%.1f%%'%s[2],'%.1f%%'%s[3]]; got=f[2:12]
        if exp!=got:
            nbad+=1; print('TABLE DIFF m=%d'%m,[ (x,y) for x,y in zip(got,exp) if x!=y])
print('table rows of the text compared (parts 0 and 9):',nrow,' rows with a difference:',nbad)
print('NP*(without A6)/NP*: at 26 %s ; first different m: %d ; max %.4f at %d'%(NPo[26]==NP[26],min(m for m in range(26,202,2) if NPo[m]!=NP[m]),max((NPo[m]/NP[m],m) for m in range(26,202,2))[0],max((NPo[m]/NP[m],m) for m in range(26,202,2))[1]))

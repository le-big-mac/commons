# searches: stems in the other final texts, stale phrases in the final text, L1's Statement 2 (a), quotation counts
import re, json, math
from fractions import Fraction as F
EV='/home/agent3/lean/lift-check/even/'
def flat(p): return re.sub(r'\s+',' ',open(p,encoding='utf-8').read())
roles=['r','j','t26','sa','sb','l1','n1','t200','l2a','l2b']
for ph in ['E1','E2','E3','Theorem E','Corollary E','role E','0.997356','joining','joined']:
    print('STEM',repr(ph),', '.join(f'{r}: {flat(EV+"below/"+r+"/result.final.md").count(ph)}' for r in roles))
for r in roles:
    t=flat(EV+'below/'+r+'/result.final.md')
    for m in re.finditer(r'\bE[123]\b|role E\b|Theorem E\b',t):
        print('  CTX',r,'…'+t[max(0,m.start()-110):m.start()+110]+'…')
E=flat(EV+'below/e/result.final.md'); E2=flat(EV+'below/e/result.as-at-second-look.md'); Er=flat(EV+'below/e/result.as-returned.md')
print()
for ph in ['four remarks','five remarks','none enters E1 or E2','in two senses','two, in R','both referees\' own programs','both my referees found it right','arith_f','quote_f','read by nobody but that referee and me',
           'the two referees looked','two more comparisons','two comparisons','three comparisons','clause (a)','Theorem L (a)','from b(3) on','proves b(2) and b(4)','the first two as bounds','two sentences quoted','three sentences quoted',
           'in two looks','both sentences are referee eb','each referee eb\'s','(1) to (3)','remarks (1)','0.99736','even sizes from 6 to 16','even m from 6 to 16','nothing between','read by nobody','137','145','quotations','not final','03:22','03:45','The two reports','three search places','five search places']:
    print('PHRASE',repr(ph),'final:',E.count(ph),' second look:',E2.count(ph))
for ph in ['four remarks','none enters E1 or E2','clause (a)','Theorem L (a)','from b(3) on','in two looks','two more comparisons','03:22','137','(1) to (3)']:
    for m in re.finditer(re.escape(ph),E):
        print('  CTX',repr(ph),'@',m.start(),'…'+E[max(0,m.start()-160):m.start()+200]+'…')
# the Corollary section
i=E.find('### Corollary E3'); j=E.find('## 3. The checks'); cor=E[i:j]; print('corollary section chars',len(cor),'; "clause (a)":',cor.count('clause (a)'),'; "Theorem L (a)":',cor.count('Theorem L (a)'),'; remarks numbered:',re.findall(r'(?<= )\((\d)\) (?=\(|For|Every|\*Added)',cor))
# as returned: the even ends
for ph in ['limit point','√(2/π) and (5/4)·√(2/π)','(5/4)·√(2/π)','liminf','limsup','between √(2/π)']:
    print('AS RETURNED',repr(ph),Er.count(ph))
for m in re.finditer(re.escape('(5/4)·√(2/π)'),Er): print('  CTX returned …'+Er[max(0,m.start()-250):m.start()+200]+'…')
# L1's Statement 2 (a)
L1=flat(EV+'below/l1/result.final.md')
for ph in ['h·g(h)² rises strictly with h','g(h) :=','g(h) =','**Statement 2']:
    for m in re.finditer(re.escape(ph),L1): print('L1 CTX',repr(ph),'…'+L1[max(0,m.start()-420):m.start()+330]+'…'); break
# referee eb's first report: what it drew
EB1=flat(EV+'below/report-referee-eb.md')
for ph in ['(U1)','(U2)','0.598414','(4/5)','limit','Corollary 4','every modulus','Corollary U','closes','two further clauses','rest directly']:
    print('EB1',repr(ph),EB1.count(ph))
EA1=flat(EV+'below/report-referee-ea.md')
for ph in ['closes','single element','b(1)','Theorem Q','two further','(I°) (b)']:
    print('EA1',repr(ph),EA1.count(ph))
# the author's quotation record
q=json.load(open(EV+'below/e/quotes_g.json',encoding='utf-8')); print('entries in quotes_g.json:',len(q))
qf=json.load(open(EV+'below/e/quotes_f.json',encoding='utf-8')); print('entries in quotes_f.json:',len(qf))
# identity for the monotony, done right: c_m = Z(m)/2^m
c=lambda m:F(math.comb(m,m//2),2**m)
print('c_(m+2)^2 (m+2)/(c_m^2 m) = (m+1)^2/(m(m+2)) at every even m <= 2000:',all(c(m+2)**2*(m+2)/(c(m)**2*m)==F((m+1)**2,m*(m+2)) for m in range(2,2001,2)))

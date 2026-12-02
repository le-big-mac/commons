import re
p='/home/agent3/lean/lift-check/even/round20/t20/result.final.md'
L=open(p,encoding='utf-8').read().split('\n')
i0=[i for i,l in enumerate(L) if l.startswith('| 3-split | equal sums')][0]
rows=[]
i=i0+2
while L[i].startswith('|'):
    c=[x.strip() for x in L[i].strip().strip('|').split('|')]
    rows.append(c); i+=1
print('rows of the table:',len(rows))
def nums(cell): return [int(x) for x in re.findall(r'(?<![\d,(])\d+(?![\d,)])',re.sub(r'\([^)]*\)','',cell))]
def last(cell): return nums(cell)[-1]
def first(cell): return nums(cell)[0]
tab={}
for c in rows:
    sp=tuple(int(x) for x in re.findall(r'\d+',c[0]))
    assert sum(sp)==20,(c[0])
    tab[sp]=c
three_even=[sp for sp in tab if len(sp)==3 and all(x%2==0 for x in sp)]
others=[sp for sp in tab if sp not in three_even]
print('three even classes:',len(three_even),three_even)
print('other rows:',len(others))
def zsum(sp,pick):
    c=tab[sp]
    if len(sp)==1: return 0
    if len(sp)==2: return pick(c[3])
    return pick(c[1])+pick(c[2])+pick(c[3])
for name,pick in (('last number of each cell (with the lemma named, † and §)',last),('first number of each cell (the Rules alone)',first)):
    vals=sorted(((zsum(sp,pick),sp) for sp in others),reverse=True)
    print(name,': largest five:',vals[:5])
c=tab[(18,2)]
print('row (18,2):',c)
print('column III of (18,2):',last(c[3]),'= 2*8984 =',2*8984,'; with 9278:',2*9278)
print('row sums check: III + N\' =',last(c[3])+last(c[4]),'row cell',c[5],'; 2*9278+2178 =',2*9278+2178)
print('threshold for closed (row <= 34434): O(18) <=',(34434-2178)//2, (34434-2178)%2)
vals=dict((sp,zsum(sp,last)) for sp in others)
v2=dict(vals); v2[(18,2)]=2*9278
print('with 9278: largest of the 36:',max((v,sp) for sp,v in v2.items()),' (18,2) reads',v2[(18,2)],'<= 30688:',v2[(18,2)]<=30688,'< 31850:',v2[(18,2)]<31850)
print('thresholds: 30688//2 =',30688//2,'; 31850//2 =',31850//2,'; 32346//2=',32346//2,'; 32872//2=',32872//2)
# does 8984 or 17968 occur elsewhere in the table
for sp,c in tab.items():
    for k,cell in enumerate(c[1:6]):
        for n in nums(cell):
            if n in (8984,17968,2*8984+2178): print('  number',n,'in row',sp,'column',k+1)
# every row: is "row" the sum of its columns (last numbers)?
bad=[]
for sp,c in tab.items():
    s=last(c[1])+last(c[2])+last(c[3])+last(c[4])
    if s!=last(c[5]): bad.append((sp,s,c[5]))
print('rows whose last numbers do not add up to the row cell:',bad)
# O(r) list in Theorem A20's Given
t=' '.join(L)
m=re.search(r'the numbers O\(r\) = ([\d, ]+) for r = 1, …, 18',t); O=[int(x) for x in m.group(1).split(',')]; print('O(r) list len',len(O),'O(18)=',O[17],'O(17)=',O[16])
# Z20's sentences
z=re.sub(r'\s+',' ',open('/home/agent3/lean/lift-check/even/round24b/z20/result.final.md',encoding='utf-8').read())
for pat in ['at most 30688','31850','the largest is \(17,3\)','36 other']:
    print('Z20:',pat,len(re.findall(pat,z)))
for m in re.finditer(r'[^.]*for each of the 36 other 3-splits[^.]*\.',z): print('  Z20 sentence:',m.group(0)[:500])
print('Z20 has 8984:',z.count('8984'),' β(18):',z.count('β(18)'),' (18,2):',z.count('(18,2)'),' 17968:',z.count('17968'),' 9278:',z.count('9278'))
# O21 table row (18,3)
o=open('/home/agent3/lean/lift-check/even/round21/o21/result.final.md',encoding='utf-8').read()
for l in o.split('\n'):
    if l.startswith('|') and re.search(r'\(18, ?3\)|\(19, ?2\)',l[:30]): print('O21 row:',l[:300])
on=re.sub(r'\s+',' ',o)
for m in re.finditer(r'[^.;]*178634[^.;]*[.;]',on): print('O21 sentence with 178634:',m.group(0)[:400])
print('62838+2*57604 =',62838+2*57604,'; 62838+2*57898 =',62838+2*57898, '; C(18,9)+9278 =',48620+9278)
t21=open('/home/agent3/lean/lift-check/even/round21/t21/result.final.md',encoding='utf-8').read()
for l in t21.split('\n'):
    if l.startswith('|') and re.search(r'\(18, ?3\)',l[:30]): print('T21 row:',l[:300])

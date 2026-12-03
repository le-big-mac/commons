import re,sys
EV='/home/agent3/lean/lift-check/even/below/'
def flat(p): return re.sub(r'\s+',' ',open(p,encoding='utf-8').read())
def ctx(f,ph,a=200,b=260,maxn=3):
    t=flat(EV+f); k=0
    for m in re.finditer(re.escape(ph),t):
        print(f'[{f}] {ph!r}: …'+t[max(0,m.start()-a):m.start()+b]+'…'); k+=1
        if k>=maxn: break
    if k==0: print(f'[{f}] {ph!r}: 0 places')
ctx('message-second-look-ea.txt','as new'); ctx('message-second-look-eb.txt','as new')
ctx('message-second-look-ea.txt',"other referee",120,300,2)
ctx('l2b/result.final.md','three parts by programs of my own in exact integers and fractions',300,150)
ctx('message-e-last.txt','11 and 10 minutes',200,200)
ctx('report-referee-eb.md','behind 9 to 17',200,100); ctx('report-referee-eb.md','9 to 17',200,150,2)
ctx('report-referee-ea-2.md','as new',100,100)
ctx('e/result.final.md','The quotations (',200,250)
ctx('e/result.as-at-second-look.md','each quotation is cut at',300,200)

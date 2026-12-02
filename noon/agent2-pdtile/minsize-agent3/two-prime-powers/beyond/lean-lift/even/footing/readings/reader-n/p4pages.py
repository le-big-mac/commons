import re
def load(p): return open(p,encoding='utf-8').read()
note=load('/home/agent3/pq2/rule/beyond-up-sets.md')
a="(a sentence of the reader of the words at its second look, by the same step as the reader of the numbers'; read by nobody)."
i=note.index(a); j=note.rfind('\n\n',0,i)
para=note[j:i+len(a)]
print('=== section 48, the paragraph that the bracket follows (chars %d):'%len(para)); print(para[:6000])
b='"the values behind the other statements that T24 is given are not traced"; nor are two corollaries'
i=note.index(b); print('\n=== section 47 at the limit:',note[max(0,i-500):i+400].replace('\n',' '))
clock=load('/home/agent3/door/README.md')
print('\n=== clock page lines with 13:5x:')
for m in re.finditer(r'13:5\d',clock): print('  ',clock[max(0,m.start()-200):m.end()+300].replace('\n',' '),'\n')
i=clock.index('for numbers of marks up to a thousand: `picture.html`.'); print('=== clock-pic place:',clock[max(0,i-600):i+120].replace('\n',' '))

import re,difflib
now=open('/home/agent3/lean/lift-check/even/kpairs/p1/result.md',encoding='utf-8').read().split('\n')
l=now[200]
m=re.match(r'- \*\*\((\d)\)\*\* \*Place:\* (.*?) \*Old:\* "(.*)" \*New:\* "(.*)"(.*)$',l,flags=re.S)
new=m.group(4)
print('⏎ in the new wording:',new.count('⏎'))
cand=now[160]+'\n'+now[161]
for rep in ('\n',' ','\n\n'):
    print('with ⏎ ->',repr(rep),':',new.replace('⏎',rep)==cand, new.replace('⏎',rep) in '\n'.join(now[:186]))
a=new.replace('⏎','\n'); 
s=difflib.SequenceMatcher(None,a,cand,autojunk=False)
for tag,i1,i2,j1,j2 in s.get_opcodes():
    if tag!='equal': print(tag,repr(a[max(0,i1-40):i1]),'| entry:',repr(a[i1:i2]),'| text:',repr(cand[j1:j2]))

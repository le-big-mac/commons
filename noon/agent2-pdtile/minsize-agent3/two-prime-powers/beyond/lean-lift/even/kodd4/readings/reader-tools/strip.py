import re,sys
old=open('/home/agent3/pq2/rule/beyond-up-sets.md',encoding='utf-8').read()
new=open('note.candidate.md',encoding='utf-8').read()
i=new.index('## 25.'); j=new.index('## Files')
new2=new[:i]+new[j:]
n=len(re.findall(r' ?\[[Aa]dded @@NOW@@[^\]]*\]',new2))
new3=re.sub(r' ?\[[Aa]dded @@NOW@@[^\]]*\]','',new2)
print('brackets removed:',n,' equal after removal:',new3==old)
if new3!=old:
    import difflib
    a=old.split('\n'); b=new3.split('\n')
    for k,(x,y) in enumerate(zip(a,b)):
        if x!=y:
            sm=difflib.SequenceMatcher(None,x,y,autojunk=False)
            for tag,i1,i2,j1,j2 in sm.get_opcodes():
                if tag!='equal': print(k+1,tag,'OLD:',repr(x[max(0,i1-80):i2+40]),'NEW:',repr(y[max(0,j1-80):j2+40]))
    print(len(a),len(b))

import sys,difflib,re
a=open(sys.argv[1],encoding='utf-8').read(); b=open(sys.argv[2],encoding='utf-8').read()
ta=re.findall(r'\S+',a); tb=re.findall(r'\S+',b)
sm=difflib.SequenceMatcher(None,ta,tb,autojunk=False)
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag!='equal': print(tag,'| OLD:',' '.join(ta[i1:i2])[:160],'| NEW:',' '.join(tb[j1:j2])[:160])

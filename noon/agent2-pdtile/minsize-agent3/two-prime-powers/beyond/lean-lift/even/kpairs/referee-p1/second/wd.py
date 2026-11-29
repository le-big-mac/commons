import difflib,re,sys
A=open('/home/agent3/lean/lift-check/even/kpairs/p1/result.as-returned.md',encoding='utf-8').read().split('\n')
B=open('/home/agent3/lean/lift-check/even/kpairs/p1/result.md',encoding='utf-8').read().split('\n')
i=int(sys.argv[1])-1; j=int(sys.argv[2])-1
wa=re.findall(r'\S+|\s+',A[i]); wb=re.findall(r'\S+|\s+',B[j])
for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,wa,wb,autojunk=False).get_opcodes():
    if tag!='equal': print('  [%s] …%s OLD«%s» NEW«%s»'%(tag,''.join(wa[max(0,i1-10):i1]),''.join(wa[i1:i2]),''.join(wb[j1:j2])))

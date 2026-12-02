import re
F='/home/agent3/lean/lift-check/even/footing/'
for f in ['report-referee-trace.md','report-referee-trace-2.md']:
    t=open(F+f,encoding='utf-8').read()
    i=t.index('## Required changes'); j=t.find('\n## ',i+5); sec=t[i:j if j>0 else len(t)]
    print('=====',f,'section chars',len(sec))
    items=re.findall(r'(?m)^(\d+)\. (.{0,160})',sec)
    print('numbered items:',len(items))
    for n,s in items: print('  ',n,s)
    print('  next head:',t[j:j+80].strip() if j>0 else None)
    # first lines of the report (verdict)
    k=t.index('## Report'); print('  begins:',t[k:k+700].replace('\n',' '))

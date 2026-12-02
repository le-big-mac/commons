import json, re
F='/home/agent3/lean/lift-check/even/footing/'
s=json.load(open(F+'trace/short.json'))
print('short.json lines:',sum(len(v) for v in s.values()),{k:len(v) for k,v in s.items()})
for k,v in s.items():
    for x in v: print(k,'| before:',x['before'][-60:],'| rest',x['rest_chars'],x['values'],x['marked'],x['texts_named_in_owner_form_that_graph3_lacks'])
for f in ['report-trace-last.md']:
    t=re.sub(r'\s+',' ',open(F+f,encoding='utf-8').read())
    for m in re.finditer(r'[^.]*\b(17|seventeen) lines[^.]*\.',t): print(f,':',m.group(0)[:600])
for f in ['report-referee-trace.md','report-referee-trace-2.md']:
    t=open(F+f,encoding='utf-8').read()
    print('=====',f)
    for l in t.split('\n'):
        if re.search(r'[Rr]equired|REQUIRED',l): print('  ',l[:260])

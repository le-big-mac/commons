import json,sys
a=json.load(open('../sa/sanum-10-200.json'))
print(type(a), len(a))
r=[x for x in a if x['m']==26][0]
for k,v in r.items(): print(k, v)

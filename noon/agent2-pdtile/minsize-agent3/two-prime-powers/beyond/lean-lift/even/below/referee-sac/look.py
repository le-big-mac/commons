import json
b=json.load(open('../search/best.json'))
print(type(b), len(b))
if isinstance(b,dict):
    for k,v in list(b.items())[:40]:
        s=json.dumps(v); print(k, s[:700])
else:
    for v in b[:40]:
        s=json.dumps(v); print(s[:700])

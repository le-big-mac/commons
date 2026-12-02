import json, sys
F='/home/agent3/lean/lift-check/even/footing/'
def show(o, d=0, k=''):
    pre='  '*d
    if isinstance(o, dict):
        print(pre+k+' dict', len(o), list(o.keys())[:12])
        if d<2:
            for kk in list(o.keys())[:8]:
                show(o[kk], d+1, str(kk))
    elif isinstance(o, list):
        print(pre+k+' list', len(o))
        if o and d<3: show(o[0], d+1, '[0]')
    else:
        print(pre+k+' ', repr(o)[:300])
for f in ['map-data.json','given4.json','trace/edges-read.json','trace/places.json']:
    print('=====',f)
    show(json.load(open(F+f)))

import json, sys
d = json.load(open(sys.argv[1]))
def show(o, pre="", depth=0):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, (dict,)):
                print(pre + repr(k) + ": dict with %d keys" % len(v))
                if depth < 3:
                    show(v, pre + "  ", depth + 1)
            elif isinstance(v, list):
                print(pre + repr(k) + ": list len %d; head %r ... tail %r" % (len(v), v[:3], v[-3:]))
            else:
                print(pre + repr(k) + ": " + repr(v)[:300])
    else:
        print(pre + repr(o)[:300])
show(d)

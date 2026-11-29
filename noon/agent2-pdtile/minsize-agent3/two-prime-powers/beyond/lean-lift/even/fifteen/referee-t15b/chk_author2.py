import json, sys, glob, os
d = sys.argv[1]
fs = sorted(glob.glob(os.path.join(d, "runr-*.out")))
print("files:", len(fs), [os.path.basename(f) for f in fs])
tot = {}
for f in fs:
    try:
        r = json.load(open(f))
    except Exception as e:
        print("not JSON:", f, e); continue
    for k, v in r.items():
        if isinstance(v, int) and not isinstance(v, bool):
            tot[k] = tot.get(k, 0) + v
keys = [k for k in tot if any(w in k.lower() for w in ("multisets", "split_13", "fail", "4652", "4654", "4650", "prop4", "formula", "cor5", "y11", "heavy5_heavy7"))]
print({k: tot[k] for k in sorted(keys)})

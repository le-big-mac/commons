# Reader's look at the picture's data: the row for 18 marks (and its neighbours), keys and values.
import json, sys
from fractions import Fraction
d = json.load(open(sys.argv[1]))
def show(x, depth=0, key=""):
    if isinstance(x, dict):
        for k, v in x.items():
            if isinstance(v, (dict, list)) and len(json.dumps(v)) > 300:
                print("  " * depth + f"{k}: ({type(v).__name__}, {len(v)} items)")
            else:
                print("  " * depth + f"{k}: {json.dumps(v)[:600]}")
print("top:", type(d).__name__, list(d.keys())[:30] if isinstance(d, dict) else len(d))
def find(x, path=""):
    if isinstance(x, dict):
        if any(x.get(k) == 18 for k in ("m", "marks", "n", "k", "size")):
            print("---- at", path); show(x)
        for k, v in x.items():
            find(v, path + "/" + str(k))
    elif isinstance(x, list):
        for i, v in enumerate(x):
            find(v, path + f"[{i}]")
find(d)

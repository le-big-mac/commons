# Reader, fourteenth look: which boxes my three files of arrangements of the eleventh look hold, and how many each
import json, sys, os
here = os.path.dirname(os.path.abspath(__file__))
for fn in ("rdr11_arrs.json", "rdr11_arrs_b.json", "rdr11_arrs_c.json"):
    J = json.load(open(os.path.join(here, fn)))
    print(fn, {k: len(v) for k, v in J.items()})

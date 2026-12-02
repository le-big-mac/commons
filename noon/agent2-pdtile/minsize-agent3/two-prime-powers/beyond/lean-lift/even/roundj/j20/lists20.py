# Role J20.  Every bracketed list of twenty integers in my brief's box, the two common briefs of round20 and the
# seven final texts, cut by program with the modulus named after it ("on Z_n"), written to lists20.json.
import re, json, sys
EV = "/home/agent3/lean/lift-check/even/"
FILES = [("brief-J (the box of role J20)", EV + "roundj/brief-j-COMMON.md"),
         ("brief-twenty-COMMON", EV + "round20/brief-twenty-COMMON.md"),
         ("brief-rows20-COMMON", EV + "round20/brief-rows20-COMMON.md")] + \
        [(r.upper() if r[0] == 't' else "R" + r[1:], EV + "round20/%s/result.final.md" % r)
         for r in ["t20", "r16a", "r16b", "r866", "r884", "r1244", "r1064"]]
pat = re.compile(r"\[(\d+(?:,\s*\d+){19})\]")
found = {}
for name, path in FILES:
    txt = open(path, encoding="utf-8").read()
    if name.startswith("brief-J"):
        a = txt.index("**Role J20")
        b = txt.index("**Role J22")
        txt = txt[a:b]
    flat = " ".join(txt.split())
    for mt in pat.finditer(flat):
        L = tuple(int(x) for x in re.split(r",\s*", mt.group(1)))
        after = flat[mt.end():mt.end() + 400]
        before = flat[max(0, mt.start() - 200):mt.start()]
        mm = re.search(r"Z_(\d+)", after)
        mb = re.findall(r"Z_(\d+)", before)
        n = int(mm.group(1)) if mm else None
        # a list in a table row of the rows brief has its modulus before it ("on Z_2835 with the split kept")
        if name == "brief-rows20-COMMON" and (n is None or "|" in after[:after.find("Z_") if "Z_" in after else 0]):
            n = 2835
        key = (L, n)
        found.setdefault(key, []).append(name)
out = [{"list": list(L), "n": n, "where": sorted(set(w)), "times": len(w)} for (L, n), w in found.items()]
json.dump(out, open("lists20.json", "w"), indent=0)
print("distinct (list, modulus) pairs of twenty integers:", len(out))
for o in out:
    print(o["n"], o["list"][:6], "...", "; ".join("%s x%d" % (w, sum(1 for z in found[(tuple(o['list']), o['n'])] if z == w)) for w in o["where"]))

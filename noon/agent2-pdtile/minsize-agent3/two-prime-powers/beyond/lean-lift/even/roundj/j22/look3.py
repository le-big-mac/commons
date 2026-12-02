# where is the 3-split DEFINED in the texts that the row texts name for their words? (single files)
import re
EVEN = "/home/agent3/lean/lift-check/even/"
files = {"T20": "round20/t20/result.final.md", "R16a": "round20/r16a/result.final.md", "T18": "round19/t18/result.final.md",
         "N1": "nine/n1/result.final.md", "N22": "round23/n22/result.final.md", "R866": "round20/r866/result.final.md",
         "R1064": "round20/r1064/result.final.md", "R1244": "round20/r1244/result.final.md", "T12": "twelve/t12/result.final.md",
         "brief22": "round22/brief-twenty-two-COMMON.md", "brief20": "round20/brief-rows20-COMMON.md"}
for name, p in files.items():
    t = re.sub(r"\s+", " ", open(EVEN + p, encoding="utf-8").read())
    ks = [m.start() for m in re.finditer(r"3-split|first split", t)]
    defs = []
    for m in re.finditer(r"(3-split|first split)[^.]{0,200}?(sizes of|the sizes|for the least j|first level j|least j)", t):
        defs.append(t[max(0, m.start() - 80):m.start() + 420])
    print("== %s: '3-split'/'first split' %d times; first hit: …%s…" % (name, len(ks), t[max(0, ks[0] - 150):ks[0] + 250] if ks else "none"))
    for d in defs[:2]:
        print("     DEFINING PLACE: …%s…" % d)
    m = re.search(r"Words as[^.]{0,200}", t)
    if m:
        print("     'Words as …': %s" % m.group(0)[:260])

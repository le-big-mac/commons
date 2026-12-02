# Picks, out of the four final texts and the brief's box, every list of eighteen numbers that
# stands with its modulus AND its count of bad signings in one of three fixed forms, and writes
# them to counted.json for count18.py (role J18).  Nothing typed: list, modulus, count are cut.
import re, json
ROOT = "/home/agent3/lean/lift-check/even/"
FILES = {"T18": ROOT + "round19/t18/result.final.md",
         "R14a": ROOT + "rows18/r14a/result.final.md",
         "R10": ROOT + "rows18/r10/result.final.md",
         "R8": ROOT + "rows18/r8/result.final.md",
         "the brief's box": ROOT + "roundj/brief-j-COMMON.md"}
L = r"\[(\d+(?:, \d+){17})\]"
forms = [("list on Z_n has COUNT", re.compile(L + r" on Z_(\d+) has (\d{5})\b"), (1, 2, 3)),
         ("on Z_n list: bad COUNT", re.compile(r"on Z_(\d+) " + L + r": bad (\d{5})\b"), (2, 1, 3)),
         ("Z_n list: COUNT bad signings", re.compile(r"Z_(\d+)[^\[\]]{0,40}" + L + r": (\d{5}) bad signings"), (2, 1, 3))]
got = {}
for name, path in FILES.items():
    txt = " ".join(open(path, encoding="utf-8").read().split())
    if name == "the brief's box":
        txt = txt[txt.index("**Role J18"):txt.index("**Role J20")]
    for fname, pat, (gl, gn, gc) in forms:
        for mo in pat.finditer(txt):
            B = tuple(int(t) for t in mo.group(gl).split(", "))
            n = int(mo.group(gn)); c = int(mo.group(gc))
            got.setdefault((B, n), []).append((name, fname, c))
items = []
for (B, n), src in got.items():
    cs = {s[2] for s in src}
    assert len(cs) == 1, (B, n, src)
    label = "; ".join(sorted({"%s (%s)" % (s[0], s[1]) for s in src}))
    items.append({"name": label, "B": list(B), "n": n, "expect": cs.pop()})
items.sort(key=lambda it: (0 if "brief" in it["name"] else 1, -it["expect"]))
json.dump(items, open("counted.json", "w"), indent=0)
for it in items:
    print(it["expect"], "Z_%d" % it["n"], it["B"], "|", it["name"])
print("RESULT pick:", len(items), "multisets with modulus and count cut from the files")

# Cuts every bracketed list of eighteen numbers out of the four final texts and the brief's box,
# with the modulus that follows it, and prints where each stands (role J18).  Nothing typed.
import re, json, sys
ROOT = "/home/agent3/lean/lift-check/even/"
FILES = {"T18": ROOT + "round19/t18/result.final.md",
         "R14a": ROOT + "rows18/r14a/result.final.md",
         "R10": ROOT + "rows18/r10/result.final.md",
         "R8": ROOT + "rows18/r8/result.final.md",
         "brief": ROOT + "roundj/brief-j-COMMON.md"}
pat = re.compile(r"\[(\d+(?:, \d+){17})\]")
found = {}
for name, path in FILES.items():
    txt = open(path, encoding="utf-8").read().replace("\n", " ")
    if name == "brief":
        a = txt.index("**Role J18"); b = txt.index("**Role J20"); txt = txt[a:b]
    for mo in pat.finditer(txt):
        B = tuple(int(t) for t in mo.group(1).split(", "))
        after = txt[mo.end():mo.end() + 260]
        mz = re.search(r"Z_(\d+)", after)
        n = int(mz.group(1)) if mz else None
        mc = re.search(r"(?:has|have|with|:) (\d{5})\b", after)
        key = (B, n)
        found.setdefault(key, []).append((name, mo.start(), after[:200], int(mc.group(1)) if mc else None))
out = []
for (B, n), places in sorted(found.items(), key=lambda kv: kv[1][0][:2]):
    print("LIST", list(B), "on Z_%s" % n)
    for name, pos, after, c in places:
        print("   in", name, "at character", pos, "| count read after it:", c, "|", after[:150].strip())
    out.append({"B": list(B), "n": n, "places": [[p[0], p[1], p[3]] for p in places]})
json.dump(out, open("multisets.json", "w"))
print("RESULT multisets:", len(out), "different (list, modulus) pairs of eighteen numbers in the five files")

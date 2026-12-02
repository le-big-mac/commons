# Every number of three or more digits in the prose of result.tpl.md (outside the placeholders) must stand
# in a quoted block, in an output of a program of this folder, in the note's section 35 or in the brief (role J18).
import re, json, glob
tpl = open("result.tpl.md", encoding="utf-8").read()
prose = re.sub(r"\{\{[^}]*\}\}", " ", tpl)
src = " ".join(v["block"] for v in json.load(open("quotes.json")).values())
for f in glob.glob("*.out"):
    if f in ("numcheck.out", "phrases.out", "phrases-full.out"): continue
    src += " " + open(f, encoding="utf-8").read()
src += " " + open("note35.txt", encoding="utf-8").read() + " " + open("/home/agent3/lean/lift-check/even/roundj/brief-j-COMMON.md", encoding="utf-8").read()
have = set(re.findall(r"\d+", src))
nums = re.findall(r"(?<![\w.])\d{3,}(?![\w])", prose)
miss = sorted({x for x in nums if x not in have}, key=int)
print("numbers of three or more digits in my prose:", len(nums), "; different ones:", len(set(nums)), "; not found in a quoted block, an output, the note's section or the brief:", miss)
print("RESULT numcheck:", "every number found" if not miss else "NOT FOUND: %s" % miss)

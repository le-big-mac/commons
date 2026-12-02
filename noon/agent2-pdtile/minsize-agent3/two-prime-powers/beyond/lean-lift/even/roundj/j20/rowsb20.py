# Role J20, check (b): each row statement, as cut: is it worded for every multiset of twenty elements of its row on
# an odd modulus, does it count the bad signings outside F_0 ("sum 0"), and is its number at most the box's?
import re, json, math
q = json.load(open("quotes20.json", encoding="utf-8"))
s = json.load(open("sums20.json", encoding="utf-8"))
TOP = s["top"]
EV = "/home/agent3/lean/lift-check/even/"
ROLES = {"T20": "t20", "R16a": "r16a", "R866": "r866", "R884": "r884", "R1244": "r1244", "R1064": "r1064"}
part1 = {}
for k, r in ROLES.items():
    t = open(EV + "round20/%s/result.final.md" % r, encoding="utf-8").read()
    part1[k] = " ".join(t[t.index("\n## 1."):t.index("\n## 2.")].split())
ROWS = [("T20-A20", "T20", None), ("R16a-R20T", "R16a", "(16,2,2)"), ("R16a-R20", "R16a", "(16,2,2)"), ("R866-R866", "R866", "(8,6,6)"),
        ("R866-plus", "R866", "(8,6,6)"), ("R1064-R1064", "R1064", "(10,6,4)"), ("R1244-R", "R1244", "(12,4,4)"),
        ("R1064-R1244", "R1064", "(12,4,4)"), ("R884-R884", "R884", "(8,8,4)"), ("T20-R884", "T20", "(8,8,4)")]
print("(b) each row statement as cut (yes/no: the words stand in the block itself; where 'odd modulus' is not in the "
      "block, whether the text's 'Setting and words' has 'n odd')")
print("    %-13s %-8s | every multiset | twenty | odd modulus (block / setting) | its row named | outside F_0 or sum 0 | a hypothesis word in the sentence of the number" % ("block", "row"))
for qid, name, row in ROWS:
    b = " ".join(q[qid]["lines"])
    every = bool(re.search(r"[Ee]very multiset|For every multiset|Let B be a multiset|Let B have|every B", b))
    twenty = "twenty elements" in b
    odd_b = "odd modulus" in b
    odd_s = bool(re.search(r"\*\*Setting and words\.\*\* (As in T20's part 1 \(\"Setting and words\"\): )?n odd", part1[name]))
    rown = True if row is None else (("3-split %s" % row) in b or ("3-split is %s" % row) in b or ("first split %s" % row) in b)
    out = bool(re.search(r"outside F_0|outside \"sum 0\"", b))
    print("    %-13s %-8s | %-14s | %-6s | %-5s / %-5s               | %-13s | %-20s |" %
          (qid, row or "39 rows", "yes" if every else "no", "yes" if twenty else "no", "yes" if odd_b else "no",
           "yes" if odd_s else "no", "yes" if rown else "no", "yes" if out else "no"))
    assert every and rown and out and (odd_b or odd_s) and (twenty or "Let B have 3-split" in b)
print("    ASSERTED for each: worded for every multiset of its row; the row named; counted outside F_0 (\"sum 0\"); "
      "'odd modulus' in the block or 'n odd' at the head of the text's 'Setting and words'")
print("    the numbers of the row statements are at most %d: asserted in sums20.py (e3)" % TOP)

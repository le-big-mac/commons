"""Referee, second look: (1) the three stems of Remark F4 in the eleven texts and the plan;
(2) stems of the old state in the revised text, with their surroundings."""
import re
E = "/home/agent3/lean/lift-check/even/"
texts = {"T24": "round24e/t24/result.final.md", "O21": "round21/o21/result.final.md", "T21": "round21/t21/result.final.md",
         "T23": "round23/t23/result.final.md", "O23": "round23/o23/result.final.md", "T18": "round19/t18/result.final.md",
         "T20": "round20/t20/result.final.md", "T22": "round22/t22/result.final.md", "R1": "root/one/result.md",
         "R3": "root/three/result.md", "Q2": "quarter/two/result.md", "plan": "below/plan/plan-below.md"}
flat = lambda p: re.sub(r"\s+", " ", open(E + p, encoding="utf-8").read())
print("(1) stems in the eleven texts and the plan (line breaks taken out; small and capital letters alike):")
for stem in ("rhombus", "cancel in two pairs", "in two pairs", "two roots of one quadratic", "modulus 1"):
    hits = {k: flat(p).lower().count(stem) for k, p in texts.items()}
    print("  %-28s %s  (in all %d)" % (stem, {k: v for k, v in hits.items() if v}, sum(hits.values())))
print()
new = flat("below/r/result.as-at-second-look.md")
print("(2) stems of the old state in the revised text (%d words):" % len(new.split()))
for stem in ("three statements", "26 elements or more", "m ≥ 26", "tested by nothing", "from T24's quotation", "as T24 quotes",
             "quoted, not proved", "not proved here", "I do not use", "forms no table", "three rules", "(8.4)",
             "read by nobody", "Statements 1 to 3", "nobody has read", "second hand", "N1's", "the plan's numbers",
             "below 26", "every number of elements", "is not among the texts"):
    pos = [m.start() for m in re.finditer(re.escape(stem), new)]
    print("### %r: %d places" % (stem, len(pos)))
    for p in pos:
        print("    …%s…" % new[max(0, p - 170):p + len(stem) + 170])

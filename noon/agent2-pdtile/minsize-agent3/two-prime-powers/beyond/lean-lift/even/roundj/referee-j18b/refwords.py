# Referee: the chain of "words as ... use them" for the 3-split, from T18 down to N1: the 'Setting and words' paragraph of each text.
import re
ROOT = "/home/agent3/lean/lift-check/even/"
F = {"T18": "round19/t18/result.final.md", "T17": "seventeen/t17/result.final.md", "T16": "seventeen/t16/result.final.md", "T15": "fifteen/t15/result.final.md",
     "T14": "fifteen/t14/result.final.md", "T13": "twelve/t13/result.final.md", "T12": "twelve/t12/result.final.md", "N1": "nine/n1/result.final.md"}
for k, p in F.items():
    t = " ".join(open(ROOT + p, encoding="utf-8").read().split())
    mo = re.search(r"\*\*Setting and words\.?\*\*|\*\*Setting\.?\*\*|\*\*Words\.?\*\*|Setting and words", t)
    print("=====", k, "| '3-split' %d times | 'least j' %d | 'The 3-split' %d" % (t.count("3-split"), t.count("least j"), t.count("The 3-split")))
    if mo:
        seg = t[mo.start():mo.start() + 2600]
        for m2 in re.finditer(r"[^.;:]*(?:[Ww]ords as|as T1\d|as N1|as in N1|as in T1\d|N1's|3-split)[^.;]*[.;]", seg):
            print("    ", m2.group(0).strip()[:420])
    if k == "N1":
        a = t.index("- *The 3-split.*"); print("     N1:", t[a:a + 700])

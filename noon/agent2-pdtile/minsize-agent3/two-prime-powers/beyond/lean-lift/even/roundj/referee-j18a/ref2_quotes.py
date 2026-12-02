# second look, referee j18a: every "> " block of the revised J18 text held against the files (line breaks taken out);
# which blocks are new against the text as returned; counts of some words in the revised text.
import re, sys
ROOT = "/home/agent3/lean/lift-check/even/"
def flat(p): return " ".join(open(ROOT + p, encoding="utf-8").read().split())
src = {"T18": "round19/t18/result.final.md", "R14a": "rows18/r14a/result.final.md", "R10": "rows18/r10/result.final.md", "R8": "rows18/r8/result.final.md",
       "N1": "nine/n1/result.final.md", "N2": "nine/n2/result.final.md", "T12": "twelve/t12/result.final.md", "T13": "twelve/t13/result.final.md", "T14": "fifteen/t14/result.final.md",
       "T15": "fifteen/t15/result.final.md", "T16": "seventeen/t16/result.final.md", "T17": "seventeen/t17/result.final.md",
       "Q3": "quarter/three/result.md", "Q1": "quarter/one/result.md", "Q2": "quarter/two/result.md",
       "report t18b-2": "round19/report-referee-t18b-2.md", "report t18c": "round19/report-referee-t18c.md",
       "report j18b": "roundj/report-referee-j18b.md", "brief19": "round19/brief-nineteen-COMMON.md", "briefJ": "roundj/brief-j-COMMON.md"}
txt = {k: flat(p) for k, p in src.items()}
sec = {k: flat(d + "result.as-at-second-look.md") for k, d in {"T18": "round19/t18/", "R14a": "rows18/r14a/", "R10": "rows18/r10/", "R8": "rows18/r8/"}.items()}
new = open(ROOT + "roundj/j18/result.as-at-second-look.md", encoding="utf-8").read()
old = open(ROOT + "roundj/j18/result.as-returned.md", encoding="utf-8").read()
oldflat = " ".join(old.split()); newflat = " ".join(new.split())
L = new.split("\n")
nb = nn = nf = 0
for i, l in enumerate(L):
    if not l.startswith("> "): continue
    b = " ".join(l[2:].split()); nb += 1
    where = [k for k, t in txt.items() if b in t]
    isnew = b not in oldflat
    if isnew: nn += 1
    if not where: nf += 1
    w2 = [k for k in where if k in sec and b in sec[k]]
    if isnew or not where:
        print("line %d | %s | in: %s | whole as at that text's second looks: %s | %d words | %s … %s" % (i + 1, "NEW" if isnew else "old", where or "NO FILE", w2 or ("-" if not any(k in sec for k in where) else "no"), len(b.split()), b[:90], b[-60:]))
print("blocks ('> ' lines) in the revised text:", nb, "; new against the text as returned:", nn, "; standing whole in none of the %d files searched:" % len(txt), nf)
for w in ["six cases", "seven cases", "of the six", "ONE text", "ten of them", "from a paragraph of T12's PROOF", "paragraph of T12's PROOF", "PROOF that was added", "four clauses from", "all 33", "the 33 rows", "Nothing more follows", "four of its clauses", "79 ", "119", " 51 ", "124 ", "read by nobody", "within two", "within 790", "within 42", "sixteen"]:
    print("count of %-34r in the revised text: %d ; in the text as returned: %d" % (w, newflat.count(w), oldflat.count(w)))

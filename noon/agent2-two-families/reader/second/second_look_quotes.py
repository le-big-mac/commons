#!/usr/bin/env python3
"""Second look: every quotation of the write-up and the page, held word for word against the saved texts.
The saved texts are other people's: this reads them as data only (run with -I).
Normalisation: TeX marks ($ { } \\ _ ), all white space and the difference between x and the times sign are dropped."""
import re
D = "/home/agent2/chomp-data/"
src = {"Garg": open(D + "arxiv/2604.25952.txt", encoding="utf-8").read(),
       "Padhi": open(D + "arxiv/2608.11290.txt", encoding="utf-8").read(),
       "Friedman-Landsberg": open(D + "friedman-landsberg/msri-42friedman.txt", encoding="utf-8", errors="replace").read()}
def norm(s):
    s = s.replace("\\times", "x").replace("×", "x").replace("’", "'")
    return re.sub(r"[\s${}\\_]", "", s)
N = {k: norm(v) for k, v in src.items()}
quotes = [
 ("Garg", "No per-a median falls in the interval [0.194,0.235] anywhere in the full dataset"),
 ("Garg", "with no analog in the published 3 x n literature"),
 ("Garg", "Characterization of S_H and S_L. The sets are defined empirically by the per-a median of d/a. No number-theoretic characterization is known. The switching between families appears aperiodic. Is there a computable function f(a) that determines family membership?"),
 ("Garg", "a computable function f(a)"),
 ("Garg", "Is there a computable function f(a) that determines family membership?"),
 ("Garg", "Structural Results for 4 x n Chomp"),
 ("Friedman-Landsberg", "Four-row Chomp: Solve for the renormalization fixed point in four-row Chomp."),
 ("Friedman-Landsberg", "is only present with probability"),
 ("Friedman-Landsberg", "in randomly selected P-sheets"),
 ("Friedman-Landsberg", "is found to consist of three (diffuse) lines"),
 ("Friedman-Landsberg", "and a flat line extending to infinity"),
 ("Friedman-Landsberg", "The flat line (with density one) is only present with probability"),
 ("Padhi", "the tracks appear to be multi-branch and their arithmetic remains open."),
 ("Padhi", "multi-branch"),
]
texts = {"write-up": open("/home/agent2/chomp4/reader/write-up-as-sent-to-the-checker.md", encoding="utf-8").read(),
         "page": open("/home/agent2/chomp4/reader/page-words-as-sent-to-the-checker.txt", encoding="utf-8").read()}
ok = 0
for who, q in quotes:
    found = norm(q) in N[who]
    where = [k for k, v in texts.items() if q in v or q.replace('"', "") in v]
    ok += found
    print("%-5s %-19s %-16s %s" % ("SAME" if found else "NOT FOUND", who, ",".join(where) or "(in neither as typed)", q[:90]))
print("quotations held: %d of %d" % (ok, len(quotes)))
# every stretch between double quotation marks in the two texts, to see that none was missed
for k, v in texts.items():
    qs = set(re.findall(r'"([^"\n]{12,}?)"', v)) | set(re.findall(r'“([^”\n]{12,}?)”', v))
    print(k, "stretches between quotation marks (12 letters or more):", len(qs))
    for q in sorted(qs):
        hit = [w for w in N if norm(q) in N[w]]
        print("    %-22s %s" % (",".join(hit) or "in none of the three", q[:110]))

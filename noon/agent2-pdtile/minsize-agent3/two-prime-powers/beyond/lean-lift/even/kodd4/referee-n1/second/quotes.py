"""quotes.py -- every passage between double quotes in the two new paragraphs that speak of the referee (and the quotation in §4),
searched as a substring in the referee's report as saved; and my wording for (b), searched in the present text."""
import re, sys
rep = open("report-referee-n1.md", encoding="utf8").read()
txt = open("n1/result.md", encoding="utf8").read().split("\n")
norm = lambda s: re.sub(r"\s+", " ", s)
repn = norm(rep)
def para(start): return next(l for l in txt if l.startswith(start))
for name, start in (("Status after the referee", "**Status after the referee"), ("What the referee's tests add", "**What the referee's tests add"), ("section 4, first paragraph", "Both texts were unrefereed")):
    p = para(start); qs = re.findall(r'"([^"]{12,})"', p)
    print(name, ": quoted passages of 12 or more characters:", len(qs))
    for q in qs:
        ok = norm(q) in repn
        print("   ", "in the report " if ok else "NOT IN REPORT ", repr(q[:90]))
b = "(b) For two disjoint edges, every one of the 24 orders leaves pairs of independent sets T, T′ with independent union uncompared (`order4.out`). They are missed coincidences when a relation joins them. On some sets of primes every order then misses coinciding pairs without an edge (for instance {3, 5, 7, 11, 13, 17, 19} with the edges 11–17, 13–19); on the set of (a), 16 of the 24 orders miss none. So the brief's thought (a) is not true of Loss − LB in general, whatever the order."
print("my wording of (b) is in my report:", norm(b) in repn, "; in the present text:", b in "\n".join(txt))
for s in ("(the eight sums ±p ± q ± s are pairwise different, so z(Y_0 ∪ {o}) = 1)", "can be larger (for one element shared between 11 and 13", "it equals W_non), but is often equal", "were unrefereed when I read them", "0.1587300395", "0.0166056167"):
    print(repr(s[:60]), "in my report:", norm(s) in repn, "; in the present text:", s in "\n".join(txt))
brief = open("brief-kodd4-COMMON.md", encoding="utf8").read()
print("the brief's sentence as quoted in (b) is in the brief:", "everything that the right side counts contains an edge pq together with at least two further primes of a relation" in brief)

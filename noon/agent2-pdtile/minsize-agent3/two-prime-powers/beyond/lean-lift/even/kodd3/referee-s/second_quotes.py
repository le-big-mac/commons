"""Second look: every passage between curly quotation marks in the three added parts that speak of the referee (new lines 5, 126, 144 of
result.md) is looked up literally (white space normalised) in the saved report on this text, and, failing that, in the report on T's text."""
import re
new = open("/home/agent3/lean/lift-check/even/kodd3/s/result.md", encoding="utf-8").read().split("\n")
def norm(s): return re.sub(r"\s+", " ", s.replace("**", "")).strip()
mine = norm(open("/home/agent3/lean/lift-check/even/kodd3/report-referee-s.md", encoding="utf-8").read())
other = norm(open("/home/agent3/lean/lift-check/even/kodd3/report-referee-t.md", encoding="utf-8").read())
for ln in (5, 126, 144):
    qs = re.findall(r"“([^”]*)”", new[ln - 1])
    print("new line", ln, ":", len(qs), "quoted passages")
    for q in qs:
        nq = norm(q)
        where = "report on S" if nq in mine else ("report on T" if nq in other else "NOT FOUND")
        if where != "report on S": print("   [%s] %s" % (where, q[:150]))

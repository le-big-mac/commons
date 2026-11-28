# usage: python -I zb.py <path-to-zbmath-json> [max_items] [textchars]
# Prints the bibliographic fields of a zbMATH Open API answer.
import json, sys

def show(it, tc):
    c = it.get("contributors", {})
    print("Zbl:", it.get("identifier"), "| id:", it.get("id"), "| db:", it.get("database"))
    print("  authors:", "; ".join(a.get("name", "") for a in c.get("authors", [])))
    t = it.get("title", {})
    print("  title:", t.get("title"), "| subtitle:", t.get("subtitle"), "| original:", t.get("original"), "| addition:", t.get("addition"))
    s = it.get("source", {})
    print("  source:", s.get("source"))
    print("  pages:", s.get("pages"))
    for se in s.get("series", []):
        print("  series:", se.get("title"), "| short:", se.get("short_title"), "| vol:", se.get("volume"), "| issue:", se.get("issue"), "| year:", se.get("year"), "| publisher:", se.get("publisher"))
    for b in s.get("book", []):
        print("  book:", json.dumps(b, ensure_ascii=False)[:500])
    print("  year:", it.get("year"))
    for l in it.get("links", []):
        print("  link:", l.get("type"), l.get("identifier"), l.get("url"))
    for e in it.get("editorial_contributions", []):
        r = e.get("reviewer") or {}
        print("  review (%s; reviewer: %s / %s):" % (e.get("contribution_type"), r.get("name"), r.get("sign")))
        print("    ", (e.get("text") or "")[:tc].replace("\n", " "))
    print("  zbmath_url:", it.get("zbmath_url"))

def main():
    path = sys.argv[1]
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    tc = int(sys.argv[3]) if len(sys.argv) > 3 else 1500
    with open(path, "rb") as f:
        d = json.loads(f.read().decode("utf-8", "replace"))
    r = d.get("result")
    if isinstance(r, dict):
        r = [r]
    if not r:
        print("no result:", json.dumps(d)[:400])
        return
    for it in r[:n]:
        show(it, tc)

main()

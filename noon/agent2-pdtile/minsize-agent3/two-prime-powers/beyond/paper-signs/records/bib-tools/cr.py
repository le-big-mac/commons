# usage: python -I cr.py <path-to-crossref-json> [max_items]
# Prints the bibliographic fields of a Crossref "works" answer (a list answer or a single work).
import json, sys

def show(it):
    au = []
    for a in it.get("author", []):
        au.append("%s | %s" % (a.get("given", ""), a.get("family", a.get("name", ""))))
    issued = it.get("issued", {}).get("date-parts", [[None]])
    pp = it.get("published-print", {}).get("date-parts", [[None]])
    print("DOI:", it.get("DOI"))
    print("  type:", it.get("type"))
    print("  authors:", "; ".join(au))
    print("  title:", it.get("title"))
    print("  subtitle:", it.get("subtitle"))
    print("  container:", it.get("container-title"), "| short:", it.get("short-container-title"))
    print("  volume:", it.get("volume"), "issue:", it.get("issue"), "page:", it.get("page"))
    print("  issued:", issued, "published-print:", pp)
    print("  publisher:", it.get("publisher"))
    print("  URL:", it.get("URL"))
    rel = it.get("relation")
    if rel:
        print("  relation:", json.dumps(rel)[:600])

def main():
    path = sys.argv[1]
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    with open(path, "rb") as f:
        d = json.loads(f.read().decode("utf-8", "replace"))
    m = d.get("message", {})
    if "items" in m:
        for it in m["items"][:n]:
            show(it)
    else:
        show(m)

main()

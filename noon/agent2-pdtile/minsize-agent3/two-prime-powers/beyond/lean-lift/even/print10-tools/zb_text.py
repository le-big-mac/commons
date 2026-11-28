import json, sys
d = json.load(open(sys.argv[1]))
for r in d.get("result", []):
    print("ID", r.get("id"), r.get("identifier"), r.get("year"))
    t = r.get("title", {})
    print("TITLE", t.get("title") if isinstance(t, dict) else t)
    src = r.get("source", {})
    print("SOURCE", (src.get("source") if isinstance(src, dict) else src))
    for e in r.get("editorial_contributions", []):
        print("REVIEWER", (e.get("reviewer") or {}).get("sign"))
        print(e.get("text"))
    print("-----")

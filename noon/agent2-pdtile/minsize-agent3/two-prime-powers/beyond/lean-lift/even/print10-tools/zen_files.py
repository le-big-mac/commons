import json, sys
d = json.load(open(sys.argv[1]))
m = d.get("metadata", {})
print("TITLE", m.get("title"))
print("DATE", m.get("publication_date"), "VERSION", m.get("version"))
print("CREATORS", "; ".join(c.get("name", "?") for c in m.get("creators", [])))
for f in d.get("files", []):
    print("FILE", f.get("key"), f.get("size"), (f.get("links") or {}).get("self"))

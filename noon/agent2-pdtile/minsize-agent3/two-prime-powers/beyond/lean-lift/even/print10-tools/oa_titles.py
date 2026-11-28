import json, sys
d = json.load(open(sys.argv[1]))
print("count", d.get("meta", {}).get("count"))
for r in d.get("results", []):
    print(r.get("publication_year"), "|", r.get("title"))

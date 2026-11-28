import json, sys
for p in sys.argv[1:]:
    d = json.load(open(p))
    items = d.get("items", [])
    print(p.split("/")[-2], "hits:", len(items), "quota", d.get("quota_remaining"))
    for it in items:
        print("   ", it.get("item_type"), it.get("question_id"), "|", (it.get("title") or "")[:110])

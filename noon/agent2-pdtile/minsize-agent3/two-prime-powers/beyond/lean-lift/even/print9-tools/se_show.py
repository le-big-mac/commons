# usage: python -I se_show.py FILE...   prints the number of hits and titles of Stack Exchange search answers
import json, sys, html

for path in sys.argv[1:]:
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            data = json.load(fh)
    except Exception as e:  # noqa
        print(path.split("/")[-2], "unreadable:", type(e).__name__)
        continue
    items = data.get("items", []) if isinstance(data, dict) else []
    print(path.split("/")[-2], ":", len(items), "hit(s)", "| quota", data.get("quota_remaining") if isinstance(data, dict) else "")
    for it in items[:8]:
        print("    [%s %s] %s" % (it.get("item_type"), it.get("question_id"), html.unescape(str(it.get("title", "")))[:110]))

# usage: python -I oeis_show.py FILE...   prints number, name and where the query digits sit, for OEIS JSON answers
import json, sys

for path in sys.argv[1:]:
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            data = json.load(fh)
    except Exception as e:  # noqa
        print(path, "unreadable:", type(e).__name__)
        continue
    if data is None:
        print(path, ": no results (null)")
        continue
    if isinstance(data, dict):
        data = data.get("results") or []
    print(path, ":", len(data), "record(s)")
    for rec in data[:8]:
        num = rec.get("number")
        name = str(rec.get("name", ""))[:160]
        dat = str(rec.get("data", ""))[:120]
        print("   A%06d | %s | %s" % (int(num), name, dat))

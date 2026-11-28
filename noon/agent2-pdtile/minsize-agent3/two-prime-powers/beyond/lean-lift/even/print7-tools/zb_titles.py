import sys, json
# usage: python3 -I zb_titles.py FILE...  -- prints id, year, authors, title for zbMATH API result lists
for p in sys.argv[1:]:
    raw = open(p, encoding="utf-8", errors="replace").read()
    try: d = json.loads(raw)
    except Exception: print(p, "unreadable:", raw[:160].replace("\n", " ")); continue
    r = d.get("result")
    print("==", p.rsplit("/", 2)[-2], "total:", (d.get("status") or {}).get("nr_total_results"), "shown:", len(r) if isinstance(r, list) else r)
    for w in (r if isinstance(r, list) else []):
        au = [a.get("name") for a in (w.get("contributors") or {}).get("authors") or []]
        print("  ", w.get("identifier"), w.get("year"), "|", "; ".join(x for x in au[:3] if x), "|", ((w.get("title") or {}).get("title") or "")[:150])

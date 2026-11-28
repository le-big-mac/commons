import sys, json
# usage: python3 -I zb_full.py FILE...   -- prints title, authors, source, year, review text of zbMATH API results
for p in sys.argv[1:]:
    raw = open(p, encoding="utf-8", errors="replace").read()
    try:
        d = json.loads(raw)
    except Exception as e:
        print("unreadable:", raw[:200].replace("\n", " ")); continue
    r = d.get("result")
    if isinstance(r, dict): r = [r]
    if not isinstance(r, list):
        print("no result list:", str(d)[:300]); continue
    print("shown:", len(r))
    for w in r[:20]:
        t = (w.get("title") or {}).get("title") or ""
        au = [a.get("name") for a in (w.get("contributors") or {}).get("authors") or []]
        src = (w.get("source") or {}).get("source") or ""
        print("--", w.get("id"), w.get("identifier"), w.get("year"), "|", t)
        print("   authors:", au)
        print("   source:", src)
        for e in (w.get("editorial_contributions") or []):
            print("   contribution type:", e.get("contribution_type"), "| reviewer:", (e.get("reviewer") or {}).get("name"))
            print("   text:", (e.get("text") or "")[:4000])
        print("   links:", [l.get("url") for l in (w.get("links") or [])][:6])

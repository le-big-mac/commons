import sys, json
# usage: python3 -I oa_show.py FILE...  -- prints id/title/year/authors of an OpenAlex work or of a result list
for p in sys.argv[1:]:
    raw = open(p, encoding="utf-8", errors="replace").read()
    try:
        d = json.loads(raw)
    except Exception:
        print("unreadable:", raw[:200].replace("\n", " ")); continue
    ws = d.get("results") if isinstance(d.get("results"), list) else [d]
    if "meta" in d: print("count:", d["meta"].get("count"), "shown:", len(ws))
    for w in ws:
        au = [a.get("author", {}).get("display_name") for a in (w.get("authorships") or [])]
        src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name")
        print("--", (w.get("id") or "").rsplit("/", 1)[-1], w.get("publication_year"), "|", (w.get("title") or "")[:160], "|", "; ".join(x for x in au[:4] if x), "|", src, "| cited_by", w.get("cited_by_count"), "| doi", w.get("doi"))

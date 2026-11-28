import json, sys
d = json.load(open(sys.argv[1]))
for r in d.get("results", []):
    print("ID", r.get("id"), "DOI", r.get("doi"), r.get("publication_date"))
    print("TITLE", r.get("title"))
    print("AUTHORS", "; ".join(a.get("author", {}).get("display_name", "?") for a in r.get("authorships", [])))
    pl = r.get("primary_location") or {}
    print("WHERE", (pl.get("source") or {}).get("display_name"), pl.get("landing_page_url"), pl.get("pdf_url"))
    inv = r.get("abstract_inverted_index")
    if inv:
        pos = {}
        for w, ps in inv.items():
            for p in ps:
                pos[p] = w
        print("ABSTRACT", " ".join(pos[k] for k in sorted(pos)))
    print("-----")

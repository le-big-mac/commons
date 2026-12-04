import json, sys
out = json.load(open(sys.argv[1])); ex = json.load(open(sys.argv[2]))
W = out["winters"]
print("winter  main: chk redp rbnu evgr nobird | north: chk redp rbnu evgr nobird | both")
for i, w in enumerate(W):
    m, n = out["main"], out["north"]
    print(w, " ", m["checklists"][i], m["redpoll"][i], m["red-breasted nuthatch"][i], m["evening grosbeak"][i],
          ex["nobird_checklists"]["main"][i], " | ", n["checklists"][i], n["redpoll"][i], n["red-breasted nuthatch"][i],
          n["evening grosbeak"][i], ex["nobird_checklists"]["north"][i], " | ", ex["both_boxes"][str(w)])
print("other winters:", ex["other_winters"])
for k in ("valid_by_reviewed_rows", "valid1_rows_with_no_positive_count", "bird_code_rows_in_boxes",
          "bird_code_rows_everywhere", "valid_forms_on_bird_rows", "alt_codes", "edges", "conflict_ids",
          "conflict_ids_in_cells", "crossfile_ids", "crossfile_ids_in_cells", "noplace_checklists", "noplace_sample",
          "nodate_checklists", "nodate_sample", "bad_rows_sample", "odd_id_samples"):
    v = ex[k]
    s = json.dumps(v)
    print("--", k, "(%d)" % (len(v) if hasattr(v, "__len__") else 1), s[:3000])
print("-- species codes:", len(ex["species_codes"]))
sc = ex["species_codes"]
odd = [c for c in sc if c != c.strip().lower()]
print("   codes not in plain lower case:", odd[:50])
for pat in ("red", "pol", "nut", "gro", "eve", "x00", "nobird", "NA"):
    print("   codes containing %r:" % pat, {c: n for c, n in sc.items() if pat in c})
print("-- any-VALID minus letter (main):")
for bird in ("redpoll", "red-breasted nuthatch", "evening grosbeak"):
    for b in ("main", "north"):
        d = [a - c for a, c in zip(ex["any_valid"][b][bird], out[b][bird])]
        d2 = [c - a for a, c in zip(ex["valid1_and_positive_count"][b][bird], out[b][bird])]
        print("  ", b, bird, "any VALID adds:", d, " needing a positive count removes:", d2)
print("-- same site, same day (cell: [site-days, site-days with 2+ SUB_IDs, extra SUB_IDs]):")
for k, v in sorted(ex["same_site_same_day"].items()):
    print("  ", k, v)

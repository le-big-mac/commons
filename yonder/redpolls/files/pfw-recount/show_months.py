import json, sys
from collections import defaultdict
ex = json.load(open(sys.argv[1]))
ym = defaultdict(int)
for k, v in ex["checklists_by_box_year_month"].items():
    boxes, y, m = k.split("|")
    for b in boxes.split(","):
        ym[(b, int(y), int(m))] += v
print("main box, winter: Dec Jan Feb | north: Dec Jan Feb")
for w in range(1987, 2025):
    print(w, [ym.get(("main", w, 12), 0), ym.get(("main", w + 1, 1), 0), ym.get(("main", w + 1, 2), 0)],
          [ym.get(("north", w, 12), 0), ym.get(("north", w + 1, 1), 0), ym.get(("north", w + 1, 2), 0)])
# all checklists by year-month, any place
allym = defaultdict(int)
for k, v in ex["checklists_by_box_year_month"].items():
    boxes, y, m = k.split("|")
    allym[(int(y), int(m))] += v
ks = sorted(allym)
print("first year-months (all places):", [(k, allym[k]) for k in ks[:14]])
print("last year-months (all places):", [(k, allym[k]) for k in ks[-14:]])
months = defaultdict(int)
for (y, m), v in allym.items():
    months[m] += v
print("checklists by month, all years, all places:", dict(sorted(months.items())))
# season against date
bad = {}
tot = 0
for k, v in ex["checklists_by_season_year_month"].items():
    pp, y, m = k.split("|")
    y, m = int(y), int(m)
    tot += v
    exp = "PFW_%d" % (y + 1 if m >= 11 else y)
    if pp != exp or m in (5, 6, 7, 8, 9, 10):
        bad[k] = v
print("checklists in all:", tot, "; with a season that is not the date's (Nov-Dec -> next year, Jan-Apr -> same) or a month May-Oct:", sum(bad.values()))
print(json.dumps(bad)[:3000])
seasons = defaultdict(int)
for k, v in ex["checklists_by_season_year_month"].items():
    seasons[k.split("|")[0]] += v
print("checklists by season:", dict(sorted(seasons.items())))
print("alt codes touching the three birds:", {k: v for k, v in ex["alt_codes"].items()
      if any(c in k for c in ("comred", "hoared", "redpol", "x00625", "rebnut", "evegro"))})
print("files:")
for f in ex["files"]:
    print("  ", f["file"], f["members"], f["rows"], f["checklists"], f["bad_length"], f["csv_errors"], f["nobird_rows"])

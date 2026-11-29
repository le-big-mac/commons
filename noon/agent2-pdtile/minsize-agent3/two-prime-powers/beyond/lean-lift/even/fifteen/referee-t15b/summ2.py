import json
ex = 0; hv = 0; fam_eq = 0
for f in ("extra-41.out", "main-13.out", "main-14.out", "nbr-61.out"):
    s = json.load(open(f))["stats15"]
    ex += s["15:multisets"]
    hv += sum(v for k, v in s.items() if k.startswith("E:heavy at 5 and 7"))
print("multisets with the referee's extra assertions on:", ex, "; of them heavy at 5 and at 7 under (13,1,1) (formula compared):", hv)
tr = json.load(open("c14-21.out"))["exhaustive"]
print("trees, exhaustive:", {k: v["trees"] for k, v in tr.items()}, "sum", sum(v["trees"] for v in tr.values()))
a = json.load(open("z125-a.out")); b = json.load(open("z125-b.out"))
print("Z_125 slices done:", tr["Z_125"]["done"], a["done"], b["done"], "sum", tr["Z_125"]["done"] + a["done"] + b["done"])
print("search evaluations:", json.load(open("search-31.out"))["evaluations"] + json.load(open("search-32.out"))["evaluations"], "climbs", json.load(open("search-31.out"))["climbs"] + json.load(open("search-32.out"))["climbs"])
s = json.load(open("main-14.out"))["stats15"]
print("main-14:", {k: v for k, v in s.items() if k.startswith("E:max") or k.startswith("15:max")})

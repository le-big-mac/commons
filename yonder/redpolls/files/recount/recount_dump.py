"""First look at the pack: structure of every JSON file, nothing computed yet.

Reads only /home/agent3/finches/recount-pack/data/*.json (as data).
"""
import json
import os

DATA = "/home/agent3/finches/recount-pack/data"

names = sorted(os.listdir(DATA))
print("files:", len(names))

print("\n== keys.json ==")
with open(os.path.join(DATA, "keys.json")) as f:
    keys = json.load(f)
for k, v in keys.items():
    print(f"  {k!r}: {v!r}")

print("\n== match files ==")
for n in names:
    if not n.startswith("match-"):
        continue
    with open(os.path.join(DATA, n)) as f:
        m = json.load(f)
    fields = ["usageKey", "acceptedUsageKey", "scientificName", "canonicalName",
              "rank", "status", "confidence", "matchType", "genus", "species",
              "genusKey", "speciesKey"]
    print(" ", n)
    for fld in fields:
        if fld in m:
            print(f"      {fld}: {m[fld]!r}")
    extra = [k for k in m if k not in fields]
    print("      other fields:", extra)

print("\n== count files ==")
print("  file | top-level keys | count | endOfRecords | n facets | field | n years | sum of years | min year | max year | missing 1989..2025 | non-4-digit names")
for n in names:
    if n.startswith("match-") or n == "keys.json":
        continue
    with open(os.path.join(DATA, n)) as f:
        d = json.load(f)
    top = sorted(d.keys())
    facets = d.get("facets", [])
    line = [n, ",".join(top), str(d.get("count")), str(d.get("endOfRecords")), str(len(facets))]
    if facets:
        fc = facets[0]
        cs = fc["counts"]
        yrs = {}
        odd = []
        for c in cs:
            nm = c["name"]
            if not (len(nm) == 4 and nm.isdigit()):
                odd.append(nm)
                continue
            if int(nm) in yrs:
                odd.append("DUP" + nm)
            yrs[int(nm)] = c["count"]
        miss = [y for y in range(1989, 2026) if y not in yrs]
        line += [fc.get("field"), str(len(cs)), str(sum(c["count"] for c in cs)),
                 str(min(yrs)), str(max(yrs)), str(miss), str(odd)]
        extra_keys = sorted(set(k for c in cs for k in c) - {"name", "count"})
        if extra_keys:
            line.append("EXTRA KEYS " + str(extra_keys))
    print("  " + " | ".join(line))

# is the probe the same as the all-birds January file?
with open(os.path.join(DATA, "probe-aves-january.json"), "rb") as f:
    a = f.read()
with open(os.path.join(DATA, "counts-all-birds-month01.json"), "rb") as f:
    b = f.read()
print("\nprobe-aves-january.json byte-identical to counts-all-birds-month01.json:", a == b)

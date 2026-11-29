import json
tot = {}; n = 0; n13 = 0; nf = 0
for f in ("x2-extra-71.out", "x2-main-72.out"):
    r = json.load(open(f)); s = r["stats15"]
    n += s["15:multisets"]; n13 += s["15:split (13,1,1)"]; nf += r["n_failures"]
    print(f, "multisets", s["15:multisets"], "with (13,1,1)", s["15:split (13,1,1)"], "failures", r["n_failures"], "seconds", r["seconds"], r["failures"][:2])
    for k, v in s.items():
        if k.startswith("X2:") or k in ("15:exactly 4652", "15:exactly 4654"):
            tot[k] = tot.get(k, 0) + v
    hv = sum(v for k, v in s.items() if k.startswith("E:heavy at 5 and 7"))
    tot["formula of (c) compared"] = tot.get("formula of (c) compared", 0) + hv
    tot["E:OBSERVATION"] = tot.get("E:OBSERVATION", 0) + sum(v for k, v in s.items() if k.startswith("E:OBSERVATION"))
print("together: multisets", n, "with (13,1,1)", n13, "failures", nf)
for k in sorted(tot): print("   ", k, tot[k])

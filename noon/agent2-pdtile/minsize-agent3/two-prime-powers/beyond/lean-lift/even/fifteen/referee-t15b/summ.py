# prints, from the outputs, the numbers that the report cites
import json, glob, os
def L(f):
    return json.load(open(f)) if os.path.exists(f) else None
tot15 = 0; tot13 = 0; f15 = 0; ex54 = 0; ex52 = 0; vi_t = 0; d14 = 0
keys = {}
for f in sorted(glob.glob("main-*.out") + glob.glob("extra-*.out") + glob.glob("nbr-*.out") + ["trial-main.out"]):
    r = L(f); s = r["stats15"]
    tot15 += s.get("15:multisets", 0); tot13 += s.get("15:split (13,1,1)", 0); f15 += r["n_failures"]
    ex54 += s.get("15:exactly 4654", 0); ex52 += s.get("15:exactly 4652", 0)
    d14 += r["stats14"].get("14:multisets", 0)
    for k, v in s.items():
        if isinstance(v, int) and not k.startswith("15:modulus") and not k.startswith("15:max") and not k.startswith("E:max"):
            keys[k] = keys.get(k, 0) + v
    mxs = {k: v for k, v in s.items() if k.startswith("15:max") or k.startswith("E:max")}
    fam = {k.replace("15:multisets, family ", ""): v for k, v in s.items() if k.startswith("15:multisets, family")}
    mods = sorted(int(k.split()[-1]) for k in s if k.startswith("15:modulus"))
    print(f, "| multisets", s.get("15:multisets"), "| (13,1,1)", s.get("15:split (13,1,1)"), "| failures", r["n_failures"], "| families", fam, "| moduli", len(mods), "from", (mods or [0])[0], "to", (mods or [0])[-1], "|", mxs)
print("FIFTEEN together: multisets", tot15, "with (13,1,1)", tot13, "failures", f15, "exactly 4654:", ex54, "exactly 4652:", ex52, "fourteen-element D analysed:", d14)
for k in sorted(keys):
    if not k.startswith("15:multisets, family"):
        print("   ", k, keys[k])
r = L("c14-21.out")
if r:
    for z, v in r["exhaustive"].items():
        print("exhaustive", z, "trees", v["trees"], "done", v["done"], "complete", v["complete"], "failures", v["failures"], {k: w for k, w in v["stats"].items() if "max" in k or "=3" in k})
    s = r["structured"]["stats"]
    print("structured fourteen: multisets", s["14:multisets"], "failures", r["structured"]["failures"], "moduli", sorted(int(k.split()[-1]) for k in s if "modulus" in k), {k: w for k, w in s.items() if "modulus" not in k})
for f in ("z125-a.out", "z125-b.out"):
    r = L(f)
    if r: print(f, {k: r[k] for k in ("trees", "first", "last", "done", "failures", "seconds")}, r["stats"])
r = L("climb14-51.out")
if r: print("climb14:", {k: r[k] for k in ("seconds", "evaluations", "climbs", "best", "ends", "n_failures")}, {k: w for k, w in r["stats"].items() if "max" in k or k == "14:multisets"})
for f in sorted(glob.glob("search-*.out")):
    r = L(f)
    print(f, {k: r[k] for k in ("seconds", "evaluations", "climbs", "best", "above_4654", "ends_of_climbs", "best_by_start")}, "best multiset", r["best_multiset"])

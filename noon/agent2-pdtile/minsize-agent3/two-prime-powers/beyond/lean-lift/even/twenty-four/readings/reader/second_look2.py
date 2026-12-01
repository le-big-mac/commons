# second look: (1) each replacement of the first report, as parsed by the author, against the sources as they now stand;
# (2) the multisets of recount-ends-1.out recounted by the reader's exact program; (3) the rows of picture-changes.txt
import json, re, math
from decimal import Decimal, getcontext
getcontext().prec = 40
D = "/home/agent3/pq2/rule-drafts/round-sec42/"
R = D + "as-second-read/"
F = json.load(open(D + "findings-reader.json"))
items = F if isinstance(F, list) else F.get("pairs", F.get("findings", F))
print("findings file:", type(F).__name__, (list(F.keys()) if isinstance(F, dict) else len(F)))
src = {}
for it in items:
    f = it["where"][0][0] if it.get("where") else None; old = it["old"]; new = it["new"]
    files = [f] if f else ["section-42.draft.md", "pieces42.md", "index-line42.txt", "owner-note42.txt", "picture-changes.txt"]
    for g in files:
        if g not in src: src[g] = open(R + g, encoding="utf-8").read()
    print(f"REPL finding named {it['name']} {it['kind']} in {f}: " + "; ".join(f"{g}: Old {src[g].count(old)}, New {src[g].count(new)}" for g in files))
import cyc_count as cc
n_ok = n_all = 0
for line in open("/home/agent3/lean/lift-check/even/twenty-four/recount-ends-1.out"):
    m = re.match(r"(\S+)\s+Z_(\d+)\s+(\d+) pairs\s+first split \(([\d, ]+)\): the search (\d+), EXACT (\d+) \((.*?)\)\s+pairs at (\[.*?\])", line)
    n = int(m.group(2)); P = eval(m.group(8)); want = int(m.group(6))
    if len(P) > 14: 
        print(f"SURVEY {m.group(1)} ({len(P)} pairs): not recounted at this look"); continue
    residues, mu = cc.from_elements([b for b in P for _ in (0, 1)], n)
    first, *_ = cc.count(n, residues, mu, verbose=False)
    tot = sum(first.values()); n_all += 1; n_ok += tot == want
    print(f"SURVEY {m.group(1)} Z_{n} first split ({m.group(4)}): the record's exact count {want}, mine {tot}: {'EQUAL' if tot == want else 'DIFFERENT'}")
print(f"SURVEY multisets recounted {n_all}, equal {n_ok}")
rec = json.load(open("/home/agent3/lean/lift-check/even/twenty-four/final24.json"))
pc = open(R + "picture-changes.txt", encoding="utf-8").read()
for m in range(32, 56, 2):
    c = rec[str(m)]["count"]
    share = Decimal(c) / Decimal(2) ** m; sc = share * Decimal(m).sqrt()
    want = f"{share:.6f}{sc:.4f}"
    mm = re.search(r"- NOW: %d(0\.\d{6})(1\.\d{4})(0\.\d{6}0\.\d{4})" % m, pc)
    print(f"PICTURECHANGES row {m}: printed share and scaled {mm.group(3) if mm else None}; from the record {want}; equal {bool(mm) and mm.group(3) == want}")

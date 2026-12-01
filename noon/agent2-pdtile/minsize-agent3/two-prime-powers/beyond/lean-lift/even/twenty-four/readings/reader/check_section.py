# the two tables of section-42.draft.md, number by number, against the reader's own counts and the record
import re, json, math
sec = open("/home/agent3/pq2/rule-drafts/round-sec42/section-42.draft.md", encoding="utf-8").read()
rec = json.load(open("/home/agent3/lean/lift-check/even/twenty-four/final24.json"))
mine = {}
for fn in ["count-24.out", "count-26-36.out"]:
    for line in open(fn):
        if line.startswith("RESULT"):
            m = int(re.search(r"m=(\d+)", line).group(1))
            mine[m] = {int(k): v for k, v in json.loads(line.split("first=")[1]).items()}
def is_pow(d, p):
    while d % p == 0: d //= p
    return d == 1
def cols(f):
    tot = sum(f.values()); s0 = f[1]
    p3 = sum(v for d, v in f.items() if d > 1 and is_pow(d, 3)); p5 = sum(v for d, v in f.items() if d > 1 and is_pow(d, 5)); p7 = sum(v for d, v in f.items() if d > 1 and is_pow(d, 7))
    w = sum(v for d, v in f.items() if d % 11 == 0 or d % 13 == 0)
    return tot, s0, p3, p5, p7, tot - s0 - p3 - p5 - p7 - w, w
bad = 0; rows = 0
for line in sec.split("\n"):
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if len(c) == 12 and re.match(r"^\d+", c[0]):
        m = int(re.match(r"^(\d+)", c[0]).group(1)); rows += 1
        tot, s0, p3, p5, p7, mixed, w = cols(mine[m])
        n = int(c[3].split("=")[0])
        want = [str(tot), str(2 ** m), str(rec[str(m)]["n"]), f"{tot * math.sqrt(m) / 2 ** m:.5f}", str(s0), str(p3), str(p5), str(p7), str(mixed), str(w)]
        have = [c[1].strip("*"), c[2], str(n), c[4], c[6], c[7], c[8], c[9], c[10], c[11]]
        fz = 1
        for p, e in re.findall(r"(\d+)(?:\^(\d+))?", c[3].split("=")[1]): fz *= int(p) ** int(e or 1)
        ok = want == have and fz == n
        if not ok: bad += 1
        print(f"SECTION TABLE row {m}: {'as my counts' if ok else 'DIFFERENT: ' + str(list(zip(want, have)))}; the factors multiply to the modulus: {fz == n}")
    if len(c) == 3 and re.match(r"^\d+$", c[0]):
        m = int(c[0]); rows += 1
        lst = [int(x) for x in c[2].split(",")]
        ok = lst == rec[str(m)]["pairs"] and int(c[1]) == rec[str(m)]["n"]
        if not ok: bad += 1
        print(f"SECTION MULTISET row {m}: {'as the record (which my program counted)' if ok else 'DIFFERENT'}")
print(f"SECTION rows read {rows}, different {bad}")
# the by-first-split list against recount-ends-1.out
lst = re.search(r"exact recounts on Z_8505\): (.*?)\.\n", sec).group(1)
pairs = re.findall(r"\((\d+), (\d+), (\d+)\) (\d+)", lst)
best = {}
for line in open("/home/agent3/lean/lift-check/even/twenty-four/recount-ends-1.out"):
    mm = re.search(r"^u24\S+\s+Z_8505\s+12 pairs\s+first split \((\d+), (\d+), (\d+)\): the search (\d+), EXACT (\d+) \((\w+)\)", line)
    if mm:
        key = tuple(int(x) for x in mm.group(1, 2, 3)); best[key] = max(best.get(key, 0), int(mm.group(5)))
sec_list = {tuple(int(x) for x in p[:3]): int(p[3]) for p in pairs}
print(f"FIRST SPLITS in the section {len(sec_list)}, in the record {len(best)}; equal as sets with their numbers: {sec_list == best}; in falling order in the section: {[int(p[3]) for p in pairs] == sorted((int(p[3]) for p in pairs), reverse=True)}")

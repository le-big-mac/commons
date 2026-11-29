"""Totals of the test outputs, for the text."""
import re, glob, ast
def dicts(pattern):
    out = []
    for f in sorted(glob.glob(pattern)):
        for line in open(f):
            m = re.match(r"seed (\d+) (\{.*?\})( \{.*?\})?", line)
            if m: out.append((f, ast.literal_eval(m.group(2)), ast.literal_eval(m.group(3).strip()) if m.group(3) else None))
    return out
def total(ds, key): return sum(d[key] for _, d, _ in ds)
s = dicts("test_strip-*.out")
print("test_strip:", [f for f, _, _ in s], {k: total(s, k) for k in s[0][1]}, "kinds:", {k: sum(b[k] for _, _, b in s) for k in s[0][2]})
for pat in ("test_l3-[0-9]*.out", "test_l3-planted-*.out"):
    l = dicts(pat); print(pat, [f for f, _, _ in l], {k: sum(d.get(k, 0) for _, d, _ in l) for k in l[-1][1]})
for f in sorted(glob.glob("test_l3_exh-*.out")) + sorted(glob.glob("test_uA-*.out")) + ["test_rel.out"]:
    try: print(f, "|", open(f).read().strip().replace("\n", " | ")[:900])
    except FileNotFoundError: print(f, "missing")

"""Adds up the outputs of test_w2.py (every run that ended with 'no failure'); test-plant.out is left out because
test-plant-2.out is the same fourteen decorations run again with the check of Proposition 4."""
import glob, re, ast
tot = {}; bydiv = {}; files = []; maxes = {}
for f in sorted(glob.glob("test-*.out")):
    if f in ("test-plant.out",) or "first-run" in f: continue
    txt = open(f).read()
    assert "no failure" in txt and "Traceback" not in txt, f
    files.append(f)
    for line in txt.splitlines():
        m = None if line.lstrip().startswith("planted") else re.match(r"\s+(\(.*?\)|\w[\w >]*): (.*)$", line)
        if not m: continue
        key, val = m.group(1), m.group(2)
        if " = " in val and " at " in val:
            k = ast.literal_eval(key) if key.startswith("(") else key
            fr = val.split(" = ")[0]; num, _, den = fr.partition("/"); x = int(num) / int(den or 1)
            if k not in maxes or x > maxes[k][0]: maxes[k] = (x, fr, f, val.split(" at ")[1][:110])
            continue
        if not val.strip().isdigit(): continue
        n = int(val)
        if key.startswith("("):
            k = ast.literal_eval(key)
            if len(k) == 3: bydiv[(k[1], k[2])] = bydiv.get((k[1], k[2]), 0) + n
            elif k[0] == "layers": tot[k] = tot.get(k, 0) + n
        else: tot[key] = tot.get(key, 0) + n
print("runs counted:", len(files), ":", " ".join(files))
for k in sorted(tot, key=str): print(f"  {k}: {tot[k]}")
print("by divisor d (pairs of a decoration and d):")
for k in sorted(bydiv, key=str): print(f"  d = {k[0]}: {k[1]}: {bydiv[k]}")
print("largest values and ratios:")
for k in sorted(maxes, key=str): print(f"  {k}: {maxes[k][1]} = {maxes[k][0]:.6f}  ({maxes[k][2]})  at {maxes[k][3]}")

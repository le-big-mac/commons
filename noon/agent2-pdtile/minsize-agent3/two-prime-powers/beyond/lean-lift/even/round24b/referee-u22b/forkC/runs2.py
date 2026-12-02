# Copy C of referee u22b (second look): the lines of "The runs" of the revised text recomputed from the output files
# of round24b/u22 by a script of my own (line by line "key: value", not summ.py), compared character by character with
# the block of the revised text; and the statistics of the runs of the fifth version (seeds from 100 on) summed by key.
import glob, os, re, sys
U = "/home/agent3/lean/lift-check/even/round24b/u22/"
TEXT = U + "result.as-at-second-look.md"
def version(seed):
    if seed in (1, 11, 21, 31): return 1
    if seed in (5, 12, 13, 14, 15, 16, 22, 41, 42): return 2
    if seed == 3 or 61 <= seed <= 76: return 3
    if seed >= 100: return 5
    return 4
runs = {}
for fn in sorted(os.listdir(U)):
    if not fn.endswith(".out") or fn.startswith("recount") or fn.startswith("three22"): continue
    lines = open(U + fn).read().split("\n")
    d = {"file": fn[:-4], "kv": {}, "kinds": [], "ok": any(l.strip() == "no assertion failed" for l in lines), "mode": None}
    for l in lines:
        if l.startswith("MODE "):
            d["mode"] = l.split()[1]; d["modeline"] = l
        elif l.startswith("    ((") and "e.g. on Z_" in l:
            key, rest = l.strip().split(": ", 1)
            num = int(rest.split()[0]); ex = rest.split("e.g. ")[1]
            mod = ex.split("on Z_")[1].split(",")[0]; md = ex.split("minimal divisors ")[1].split("]")[0] + "]"
            d["kinds"].append((key, num, mod, md))
        elif l.startswith("  ") and ": " in l and not l.startswith("    "):
            k, v = l.strip().rsplit(": ", 1)
            d["kv"].setdefault(k, v)
    runs[fn] = d
def num(d, k):
    v = d["kv"].get(k)
    if v is None: return 0
    return int(v.split()[0])
out = []
for fn, d in runs.items():
    if fn.startswith("o15"):
        txt = open(U + fn).read()
        a = re.search(r"multisets: (\d+);", txt).group(1); b = re.search(r"with a bad signing: (\d+)", txt).group(1)
        out.append("o15 (Fact O15, fifteen elements; %s): multisets %s; with a bad signing %s" % (fn, a, b))
fam = {}; tot = {}; yp = 0; unfinished = []
for fn, d in runs.items():
    if fn.startswith("o15"): continue
    if not d["ok"]: unfinished.append(fn); continue
    m = re.search(r"-(\d+)\.out$", fn); seed = int(m.group(1)) if m else 5
    v = version(seed)
    lexc = d["kv"].get("the largest |Exc|", "0").split()[0]
    vals = [num(d, "multisets"), num(d, "multisets with N' not empty"), num(d, "S3II: signings with at least two minimal divisors"), int(lexc), num(d, "the largest number of minimal divisors of a signing")]
    yp += num(d, "(Y): pairs of divisors tested") + num(d, "(Y2): pairs of divisors tested")
    f = fam.setdefault(d["mode"], {"files": [], "n": [0, 0, 0], "mx": 0, "mm": 0})
    f["files"].append("%s (v%d)" % (d["file"], v))
    for i in range(3): f["n"][i] += vals[i]
    f["mx"] = max(f["mx"], vals[3]); f["mm"] = max(f["mm"], vals[4])
    t = tot.setdefault(v, [0, 0, 0, 0]); t[0] += 1
    for i in range(3): t[i + 1] += vals[i]
for mode in sorted(fam):
    f = fam[mode]
    out.append("%s: %s: multisets %d; with N' not empty %d; signings with at least two minimal divisors %d; largest |Exc| %d; largest number of minimal divisors %d" % (mode, ", ".join(f["files"]), f["n"][0], f["n"][1], f["n"][2], f["mx"], f["mm"]))
for v in sorted(tot):
    out.append("version %d, all its runs: %d runs; multisets %d; with N' not empty %d; signings with at least two minimal divisors %d" % (v, tot[v][0], tot[v][1], tot[v][2], tot[v][3]))
out.append("(Y), (Y2): pairs of divisors tested, all runs (a pair is counted for every multiset): %d" % yp)
errs = [fn for fn in os.listdir(U) if fn.endswith(".err") and os.path.getsize(U + fn) > 0]
out.append('every run ended with "no assertion failed": %s; error files that are not empty: %s' % ("yes" if not unfinished else "NO: " + ", ".join(unfinished), ", ".join(errs) if errs else "none"))
# the block of the text
T = open(TEXT).read().split("\n")
i0 = next(i for i, l in enumerate(T) if l.startswith("o15 (Fact O15"))
block = []
i = i0
while not T[i].startswith("```"):
    block.append(T[i]); i += 1
nb = len(out)
same = sum(1 for a, b in zip(out, block[:nb]) if a == b)
print("count lines of 'The runs': mine %d; equal character by character to the text's first %d lines: %d" % (nb, nb, same))
for a, b in zip(out, block[:nb]):
    if a != b: print("  MINE: " + a); print("  TEXT: " + b)
# the kinds lines and the Fact T'' line
kinds = {}
t2 = {}
for fn, d in runs.items():
    for key, n_, mod, md in d["kinds"]:
        kinds[key] = kinds.get(key, 0) + n_
    for k, v in d["kv"].items():
        if k.startswith("Fact T'': largest number"):
            lst = k.split("under ")[1]
            t2[lst] = max(t2.get(lst, 0), int(v))
rest = block[nb:]
print("the text's remaining lines of the block: %d" % len(rest))
for l in rest:
    m = re.match(r"  (\(\(.*\), \d+\)): (\d+); on Z_(\d+), minimal divisors (\[[^\]]*\]) \(([^)]*)\)", l)
    if m:
        k = m.group(1); ok = kinds.get(k) == int(m.group(2))
        d = runs[m.group(5)]
        okex = any(kk == k and mod == m.group(3) and md == m.group(4) for kk, n_, mod, md in d["kinds"])
        print("  kind %s: text %s, files %s: %s; the named example stands in %s: %s" % (k, m.group(2), kinds.get(k), "EQUAL" if ok else "DIFFERENT", m.group(5), okex))
    elif l.startswith("Fact T''"):
        mine = "; ".join("%s: %d" % (k, t2[k]) for k in sorted(t2) if t2[k])
        print("  Fact T'' line: mine [%s]; in the text's line: %s; lists with 0 in the files: %d" % (mine, mine in l, sum(1 for k in t2 if not t2[k])))
    else:
        print("  (heading) " + l[:90])
print("kinds in the files that the text's block does not list:", [k for k in kinds if not any(k in l for l in rest)])
# the fifth version's runs
print("---- the runs of the fifth version (seed >= 100), statistics summed by key (max for 'largest')")
agg = {}; n5 = 0; files5 = []
for fn, d in runs.items():
    m = re.search(r"-(\d+)\.out$", fn)
    if not m or int(m.group(1)) < 100: continue
    n5 += 1; files5.append(fn)
    for k, v in d["kv"].items():
        try: x = int(v.split()[0])
        except ValueError: continue
        if "largest" in k: agg[k] = max(agg.get(k, 0), x)
        else: agg[k] = agg.get(k, 0) + x
print("runs:", n5, files5)
for k in sorted(agg): print("  %s: %d" % (k, agg[k]))

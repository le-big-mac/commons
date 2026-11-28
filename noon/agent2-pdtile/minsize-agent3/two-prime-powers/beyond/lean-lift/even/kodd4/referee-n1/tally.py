"""tally.py -- totals over the output files (counts are read from the files, not typed)"""
import re, glob
tot = dict(sysall=0, sysrand=0, three=0, nested=0, at3=0, graphs=0)
rows = []
for fn in sorted(glob.glob("sys_*.out")):
    t = open(fn).read()
    pr = re.search(r"primes (\[[^\]]*\])", t).group(1)
    kind = "every system" if "EVERY system" in t else ("STOPPED" if "STOPPED" in t else "random")
    sh = int(re.search(r"with a shared element: (\d+)", t).group(1)); g = int(re.search(r"sharing graphs with an edge: (\d+)", t).group(1))
    th = int(re.search(r"3 or more primes: (\d+)", t).group(1)); ne = int(re.search(r"inside another A_q: (\d+)", t).group(1)); a3 = int(re.search(r"\(3\): (\d+)", t).group(1))
    fails = [int(x) for x in re.search(r"failures: (.*)", t).group(1).replace("0.5351", "").replace("0.4649", "").replace("Lemma 1", "").replace("Theorem 1", "").replace("Cor. 2", "").replace("Lemma 3", "").replace("Lemma 4", "").replace("W_3", "").split() if x.strip(";").isdigit()]
    eq = int(re.search(r"LB_lex in (\d+)", t).group(1)); mr = re.search(r"W_non = ([\d.\-]+)", t).group(1)
    rows.append((pr, kind, sh, g, th, ne, a3, sum(fails), eq, mr))
    tot["sysall" if kind == "every system" else "sysrand"] += sh; tot["three"] += th; tot["nested"] += ne; tot["at3"] += a3
print("| primes | systems with a shared element | kind | sharing graphs | element in 3 or more primes | some A_p inside another | edge at 3 | failures (all checks) | N = W_ind - LB_lex | smallest (K_fam - N)/W_non |")
print("|---|---|---|---|---|---|---|---|---|---|")
for r in rows: print("| %s | %d | %s | %d | %d | %d | %d | %d | %d | %s |" % (r[0].strip("[]"), r[2], r[1], r[3], r[4], r[5], r[6], r[7], r[8], r[9]))
print("systems with a shared element: enumerated completely", tot["sysall"], "; random (different within a run)", tot["sysrand"], "; sum", tot["sysall"] + tot["sysrand"],
      "; with an element in 3 or more primes", tot["three"], "; with a nested pair", tot["nested"], "; with an edge at 3", tot["at3"])
six = sum(r[2] for r in rows if len(r[0].split(",")) == 6); seven = sum(r[2] for r in rows if len(r[0].split(",")) == 7); print("on six primes:", six, "; on seven primes:", seven)
print()
g = s = c = 0; gp = sp = cp = 0
for fn in sorted(glob.glob("l3_*.out")):
    t = open(fn).read()
    a = int(re.search(r"graphs with an edge: (\d+)", t).group(1)); b = int(re.search(r"signings examined: (\d+)", t).group(1)); d = int(re.search(r"with a coincidence: (\d+)", t).group(1))
    fl = int(re.search(r"Lemma 3 fails: (\d+)", t).group(1)); nb = int(re.search(r"not enough: (\d+)", t).group(1)); w = re.search(r"weights (\[[^\]]*\]) \(([^)]*)\)", t)
    print("| %s | %s | %d %s | %d | %d | %d | %d |" % (w.group(1).strip("[]"), "primes" if w.group(2) == "primes" else "not primes", a, "every graph" if "(every one)" in t else "random", b, d, fl, nb))
    if w.group(2) == "primes": gp += a; sp += b; cp += d
    else: g += a; s += b; c += d
print("Lemma 3: prime weights: graphs", gp, "signings", sp, "with a coincidence", cp, "; other weights: graphs", g, "signings", s, "with a coincidence", c)
print()
for fn in sorted(glob.glob("l1_*.out")): print(open(fn).read().strip())
t = open("l2test.out").read()
print("Lemma 2: graphs", sum(int(x) for x in re.findall(r"graphs (\d+)", t)), "; cases", sum(int(x) for x in re.findall(r"cases \(T, T'\) (\d+)", t)), "; failures", sum(int(x) for x in re.findall(r"failures (\d+)", t)))

# g_ref.py -- second look: my own check of what is newer than the second looks among all that the REVISED text quotes
# (blocks and phrases), compared with the table of its part 2 (g); and the holding of every blockquote of the revised text.
import re, sys, os
EVEN = "/home/agent3/lean/lift-check/even/"
J2 = EVEN + "round24e/j24/result.as-at-second-look.md"
def flat_s(s): return " ".join(s.split())
def flat(p): return flat_s(open(p, encoding="utf-8").read())
FIN = {k: EVEN + f"round24e/{k.lower()}/result.final.md" for k in ["T24", "R1644", "R1464", "R1284", "R10104", "R1266", "R1086", "R888", "P24"]}
FIN.update({k: EVEN + f"round24d/{k.lower()}/result.final.md" for k in ["R20h", "R20a", "R20b", "Z20b"]})
FIN["N24"] = EVEN + "round-n24/n24/result.final.md"
T = {k: flat(v) for k, v in FIN.items()}
T2 = {k: flat(v.replace("result.final.md", "result.as-at-second-look.md")) for k, v in FIN.items()}
OTHER = {"R1084": "round22/r1084", "R886": "round22/r886", "W18": "round22/w18", "Z20": "round24b/z20", "U22": "round24b/u22", "H24": "round24b/h24",
         "T14": "fifteen/t14", "T16": "seventeen/t16", "R866": "round20/r866", "R16a": "round20/r16a", "T22": "round22/t22", "R1066": "round22/r1066"}
TO = {}
for k, v in OTHER.items():
    p = EVEN + v + "/result.final.md"
    if os.path.exists(p): TO[k] = flat(p)
BRIEFS = {"brief-j24": EVEN + "round24e/brief-j24.md", "report-j24a": EVEN + "round24e/report-referee-j24a.md", "report-j24b": EVEN + "round24e/report-referee-j24b.md",
          "common-e": EVEN + "round24e/brief-twenty-four-e-COMMON.md", "common-d": EVEN + "round24d/brief-twenty-four-d-COMMON.md", "common-b": EVEN + "round24b/brief-twenty-four-b-COMMON.md",
          "common-22": EVEN + "round22/brief-twenty-two-COMMON.md"}
TB = {k: flat(v) for k, v in BRIEFS.items() if os.path.exists(v)}
j = open(J2, encoding="utf-8").read()
lines = j.split("\n")
# the table of (g) as the text has it
ga = j.index("**(g) What is newer than the second looks"); gb = j.index("**(h) The sums that the two reports name")
gt = j[ga:gb]
tab_blocks = re.findall(r"^\| block `([^`]+)`: (.*?)… \| ([^|]+) \| ([^|]+) \|$", gt, flags=re.M)
tab_phr = re.findall(r"^\| phrase: (.*?) \| ([^|]+) \| ([^|]+) \|$", gt, flags=re.M)
print(f"table of (g): {len(tab_blocks)} blocks, {len(tab_phr)} phrases")
what = sys.argv[1]
if what == "blocks":
    nb = 0; newer = []; nowhere = []
    for i, ln in enumerate(lines, 1):
        if not ln.startswith(">"): continue
        q = flat_s(ln[1:])
        if len(q) < 12: continue
        nb += 1
        where = [k for k in T if q in T[k]]
        wo = [k for k in TO if q in TO[k]] + [k for k in TB if q in TB[k]]
        if not where and not wo:
            nowhere.append((i, q))
            continue
        for k in where:
            if q not in T2[k]:
                newer.append((i, k, q))
        print(f"line {i}: {len(q.split())} words, '{q[:48]}': whole in {where + wo}" + ("" if all(q in T2[k] for k in where) else "  NOT WHOLE IN SECOND-LOOK COPY of " + str([k for k in where if q not in T2[k]])))
    print(f"blockquote lines: {nb}; whole in no file searched: {len(nowhere)}")
    for i, q in nowhere:
        print(f"   NOWHERE line {i}: '{q[:160]}'")
    print(f"block lines newer than the second looks (text, line): {[(k, i) for i, k, q in newer]}")
    # against the table
    for i, k, q in newer:
        hit = [lab for lab, beg, txt, st in tab_blocks if q.startswith(beg.strip()[:60]) or beg.strip()[:60] in q]
        print(f"   newer block line {i} ({k}) '{q[:50]}': in the table of (g) as {hit}")
    for lab, beg, txt, st in tab_blocks:
        b = beg.strip()[:60]
        mine = [i for i, k, q in newer if q.startswith(b) or b in q]
        print(f"   table block {lab} ({txt.strip()}): among my newer lines: {mine}")
if what == "phrases":
    cand = {}
    for i, ln in enumerate(lines, 1):
        if ln.startswith(">") or ln.startswith("    ") or ln.startswith("```"): continue
        if ga <= sum(len(x) + 1 for x in lines[:i-1]) < gb: continue          # not the table of (g) itself
        s = ln.replace("“", '"').replace("”", '"')
        pos = [m.start() for m in re.finditer('"', s)]
        for a in range(len(pos)):
            for b in range(a + 1, min(a + 6, len(pos))):
                q = flat_s(s[pos[a] + 1: pos[b]])
                if len(q) >= 12 and not q.startswith(("…", ",", ")", ";", ":", ".")):
                    cand.setdefault(q, set()).add(i)
    found = {}
    for q, ls in cand.items():
        where = [k for k in T if q in T[k]]
        if where: found[q] = (where, ls)
    # drop a candidate that strictly contains another found candidate spanning inner quotation marks only if both found (keep both)
    newer = {q: ([k for k in w if q not in T2[k]], w, ls) for q, (w, ls) in found.items() if any(q not in T2[k] for k in w)}
    allnew = {q: v for q, v in newer.items() if len(v[0]) == len(v[1])}      # in no second-look copy of a text that holds it
    print(f"candidate phrases of 12 characters or more between quotation marks: {len(cand)}; standing whole in one of the fourteen texts: {len(found)}; "
          f"not in the second-look copy of some text that holds them: {len(newer)}; of every text that holds them: {len(allnew)}")
    tp = [(p.strip().rstrip("…").strip(), t.strip()) for p, t, st in tab_phr]
    for q, (nw, w, ls) in sorted(newer.items(), key=lambda kv: min(kv[1][2])):
        cov = [p for p, t in tp if q.startswith(p) or p.startswith(q) or p in q or q in p]
        print(f"  lines {sorted(ls)[:4]}: \"{q[:120]}\": holds in {w}; not in second-look copy of {nw}; in the table of (g): {'yes' if cov else 'NO'}")
    for p, t in tp:
        mine = [q for q in newer if q.startswith(p) or p.startswith(q) or p in q or q in p]
        inj = any(p in flat_s(l.replace("“", '"').replace("”", '"')) for l in lines)
        w = [k for k in T if p in T[k]]; w2 = [k for k in w if p in T2[k]]
        print(f"  table phrase \"{p[:80]}\" ({t}): stands in {w}; in second-look copies of {w2}; among my newer: {'yes' if mine else 'NO'}")

"""Referee ea, second look: every quoted string of the revised joining text against the sources (final texts of Theorem L among them),
line breaks taken out. Block quotations by sub-paragraph and by the author's cut marks; quoted strings of the running text by pairs of
quote marks (the longest that stands in a source). For each: the sources; a flag when it stands in a copy of Theorem L as returned or
as at the second look and NOT in the final text of the same author."""
import re, hashlib
EV = "/home/agent3/lean/lift-check/even/"
P = dict(
    R="below/r/result.final.md", T200="below/t200/result.final.md", N="below/n1/result.final.md", L1="below/l1/result.final.md",
    T24="round24e/t24/result.final.md", T26="below/t26/result.final.md", R3="root/three/result.md",
    L2aF="below/l2a/result.final.md", L2bF="below/l2b/result.final.md",
    L2aR="below/l2a/result.as-returned.md", L2bR="below/l2b/result.as-returned.md",
    L2a2="below/l2a/result.as-at-second-look.md", L2b2="below/l2b/result.as-at-second-look.md",
    T200r="below/t200/result.as-returned.md", Nr="below/n1/result.as-returned.md", L1r="below/l1/result.as-returned.md",
    SA="below/sa/result.final.md",
    raa="below/report-referee-l2aa.md", rab="below/report-referee-l2ab.md", rac="below/report-referee-l2ac.md",
    rba="below/report-referee-l2ba.md", rbb="below/report-referee-l2bb.md", rbc="below/report-referee-l2bc.md",
    raa2="below/report-referee-l2aa-2.md", rab2="below/report-referee-l2ab-2.md", rac2="below/report-referee-l2ac-2.md",
    rba2="below/report-referee-l2ba-2.md", rbb2="below/report-referee-l2bb-2.md", rbc2="below/report-referee-l2bc-2.md",
    briefE="below/brief-below-e.md", briefRoot="root/brief-root.md", reb="below/report-referee-eb.md",
    repEafter="below/report-e-after-referees.md", msg2="below/message-second-look-ea.txt", briefEA="below/brief-referee-ea.md",
)
def flat(s): return re.sub(r"\s+", " ", s)
T = {}
for k, v in P.items():
    with open(EV + v, encoding="utf-8") as f:
        T[k] = flat(f.read())
with open(EV + "below/e/result.as-at-second-look.md", encoding="utf-8") as f:
    E = f.read()
print("RESULT sha256 of the revised text:", hashlib.sha256(E.encode("utf-8")).hexdigest())
for k in ("L2aF", "L2bF"):
    with open(EV + P[k], "rb") as f:
        h = hashlib.sha256(f.read()).hexdigest()
    print("RESULT sha256", k, h, "; stands in the revised text:", h in E)
def where(s): return [k for k in T if s in T[k]]
def stale(w):
    a = ("L2aR" in w or "L2a2" in w) and "L2aF" not in w
    b = ("L2bR" in w or "L2b2" in w) and "L2bF" not in w
    onlyold = all(k in ("L2aR", "L2a2", "L2bR", "L2b2", "T200r", "Nr", "L1r", "raa", "rab", "rac", "rba", "rbb", "rbc", "raa2", "rab2", "rac2", "rba2", "rbb2", "rbc2", "reb", "repEafter", "msg2", "briefEA") for k in w)
    return (a or b), onlyold
paras = [p for p in re.split(r"\n\s*\n", E) if p.strip()]
out = []; nb = nbf = nq = 0; unc = []; flags = []
i = 0
# block quotations: lines beginning with '>' (consecutive, also across '>' alone lines)
lines = E.split("\n")
blocks = []; cur = []
for ln_no, l in enumerate(lines, 1):
    if l.startswith(">"):
        cur.append((ln_no, l))
    else:
        if cur: blocks.append(cur); cur = []
if cur: blocks.append(cur)
for blk in blocks:
    subs = []; c = []; first = blk[0][0]
    for ln_no, l in blk:
        s = re.sub(r"^>\s?", "", l)
        if s.strip() == "":
            if c: subs.append((c[0][0], " ".join(x[1] for x in c))); c = []
        else:
            c.append((ln_no, s))
    if c: subs.append((c[0][0], " ".join(x[1] for x in c)))
    for ln_no, sub in subs:
        body = flat(sub).strip()
        parts = body.split("[…]")
        i = 0
        while i < len(parts):
            j = len(parts); found = None
            while j > i:
                cand = "[…]".join(parts[i:j]).strip()
                for cc in (cand, cand.strip("*").strip(), cand.rstrip("*").strip(), cand.lstrip("*").strip()):
                    if not cc: continue
                    w = where(cc)
                    if w: found = (cc, w); break
                if found: break
                j -= 1
            if found:
                cc, w = found; nb += 1
                st, oo = stale(w)
                out.append(f"BLOCK line {ln_no} len {len(cc)}: {w}{' STALE' if st else ''} :: {cc[:70]} … {cc[-60:]}")
                if st: flags.append(out[-1])
                i = j
            else:
                if parts[i].strip():
                    nb += 1; nbf += 1
                    out.append(f"BLOCK line {ln_no} len {len(parts[i].strip())}: NOT FOUND :: {parts[i].strip()[:200]} … {parts[i].strip()[-120:]}")
                i += 1
for ln_no, line in enumerate(lines, 1):
    if line.startswith(">") or not line.strip(): continue
    t = flat(line.replace("\\|", "|"))
    qs = [m.start() for m in re.finditer('"', t)]
    if len(qs) < 2: continue
    spans = []
    for a in range(len(qs)):
        for b in range(len(qs) - 1, a, -1):
            s = t[qs[a] + 1:qs[b]]
            if len(s) < 4: continue
            w = where(s)
            if w:
                spans.append((qs[a], qs[b], w, s)); break
    maxi = [s for s in spans if not any((o[0] <= s[0] and s[1] <= o[1]) and o is not s for o in spans)]
    for s in maxi:
        nq += 1
        st, oo = stale(s[2])
        out.append(f"QUOTE line {ln_no} len {len(s[3])}: {s[2]}{' STALE' if st else ''} :: {s[3][:90]}{' … ' + s[3][-60:] if len(s[3]) > 150 else s[3][90:]}")
        if st and len(s[3]) >= 12: flags.append(out[-1])
    for a in range(len(qs) - 1):
        seg = t[qs[a] + 1:qs[a + 1]]
        if not any(o[0] <= qs[a] and qs[a + 1] <= o[1] for o in maxi):
            unc.append((ln_no, seg))
with open("qcheck2.out", "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n\n==== UNCOVERED ====\n")
    for ln_no, seg in unc:
        f.write(f"UNCOV line {ln_no} len {len(seg)} :: {seg[:300]}\n")
    f.write("\n==== FLAGS (stands in an older copy of Theorem L and not in the final text of the same author) ====\n" + "\n".join(flags) + "\n")
n40 = sum(1 for o in out if o.startswith("QUOTE") and int(o.split(" len ")[1].split(":")[0]) >= 40)
n200 = sum(1 for o in out if o.startswith("QUOTE") and int(o.split(" len ")[1].split(":")[0]) >= 200)
print(f"RESULT block pieces {nb}, not found {nbf}; matched quotations in running text {nq} (of 40 characters or more: {n40}; of 200 or more: {n200}); uncovered segments {len(unc)}; flags {len(flags)}")

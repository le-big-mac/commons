"""Referee ea: hold every quoted string of the joining text against the sources, line breaks taken out.
For every paragraph: every pair of quote marks (i<j) whose inside stands in a source; the maximal ones are printed
with the sources where they stand; the segments between consecutive quote marks that no matched span covers are
printed too (to be read: the author's own words between two quotations, or a quotation that stands nowhere).
Block quotations (lines beginning with '>') are split at '[…]' and each piece searched whole."""
import re, sys, json

EV = "/home/agent3/lean/lift-check/even/"
P = dict(
    R=EV + "below/r/result.final.md", T200=EV + "below/t200/result.final.md",
    N=EV + "below/n1/result.final.md", L1=EV + "below/l1/result.final.md",
    T24=EV + "round24e/t24/result.final.md", T26=EV + "below/t26/result.final.md",
    R3=EV + "root/three/result.md", L2a=EV + "below/l2a/result.as-returned.md",
    L2b=EV + "below/l2b/result.as-returned.md",
    L2a2=EV + "below/l2a/result.as-at-second-look.md", L2b2=EV + "below/l2b/result.as-at-second-look.md",
    T200r=EV + "below/t200/result.as-returned.md", Nr=EV + "below/n1/result.as-returned.md",
    L1r=EV + "below/l1/result.as-returned.md", SA=EV + "below/sa/result.final.md",
    raa=EV + "below/report-referee-l2aa.md", rab=EV + "below/report-referee-l2ab.md",
    rac=EV + "below/report-referee-l2ac.md", rba=EV + "below/report-referee-l2ba.md",
    rbb=EV + "below/report-referee-l2bb.md", rbc=EV + "below/report-referee-l2bc.md",
    briefE=EV + "below/brief-below-e.md", repa=EV + "below/report-l2a.md", repb=EV + "below/report-l2b.md",
)
def flat(s):
    return re.sub(r"\s+", " ", s)
T = {}
for k, v in P.items():
    with open(v, encoding="utf-8") as f:
        T[k] = flat(f.read())
with open(EV + "below/e/result.as-returned.md", encoding="utf-8") as f:
    E = f.read()

def where(s):
    return [k for k in T if s in T[k]]

paras = [p for p in re.split(r"\n\s*\n", E) if p.strip()]
out = []
nq = 0; nblock = 0; nfail_block = 0
uncovered_all = []
for pi, p in enumerate(paras):
    lines = p.split("\n")
    isblock = all(l.startswith(">") for l in lines)
    if isblock:
        body = flat(" ".join(re.sub(r"^>\s?", "", l) for l in lines)).strip()
        pieces = [x.strip() for x in body.split("[…]") if x.strip()]
        for piece in pieces:
            nblock += 1
            w = where(piece)
            if not w:
                # try trimming trailing/leading markdown stars
                piece2 = piece.strip("*").strip()
                w2 = where(piece2)
                nfail_block += (0 if w2 else 1)
                out.append(f"BLOCK para {pi} len {len(piece)}: {'TRIMMED-STARS ' + str(w2) if w2 else 'NOT FOUND'} :: {piece[:90]} … {piece[-70:]}")
            else:
                out.append(f"BLOCK para {pi} len {len(piece)}: {w} :: {piece[:70]} … {piece[-50:]}")
        continue
    # ordinary paragraph or table row(s): handle each line (table rows are lines)
    for li, line in enumerate(lines):
        t = flat(line.replace("\\|", "|"))
        qs = [m.start() for m in re.finditer('"', t)]
        if len(qs) < 2:
            continue
        spans = []
        for a in range(len(qs)):
            best = None
            for b in range(len(qs) - 1, a, -1):
                s = t[qs[a] + 1:qs[b]]
                if len(s) < 4:
                    continue
                w = where(s)
                if w:
                    best = (qs[a], qs[b], w, s)
                    break
            if best:
                spans.append(best)
        # maximal spans
        maxi = [s for s in spans if not any((o[0] <= s[0] and s[1] <= o[1]) and o is not s for o in spans)]
        for s in maxi:
            nq += 1
            out.append(f"QUOTE para {pi} line {li} len {len(s[3])}: {s[2]} :: {s[3][:80]}{' … ' + s[3][-50:] if len(s[3]) > 130 else s[3][80:]}")
        # uncovered segments between consecutive quote marks
        for a in range(len(qs) - 1):
            seg = t[qs[a] + 1:qs[a + 1]]
            cov = any(o[0] <= qs[a] and qs[a + 1] <= o[1] for o in maxi)
            if not cov:
                uncovered_all.append((pi, li, seg))
with open("qcheck.out", "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
    f.write("\n==== UNCOVERED segments between consecutive quote marks (to be read) ====\n")
    for pi, li, seg in uncovered_all:
        f.write(f"UNCOV para {pi} line {li} len {len(seg)} :: {seg[:260]}\n")
    f.write(f"\nRESULT paragraphs {len(paras)}; block pieces {nblock}, of them not found {nfail_block}; maximal matched quotations in running text {nq}; uncovered segments {len(uncovered_all)}\n")
print(f"RESULT paragraphs {len(paras)}; block pieces {nblock}, of them not found {nfail_block}; maximal matched quotations in running text {nq}; uncovered segments {len(uncovered_all)}")

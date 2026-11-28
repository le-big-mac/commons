"""Part C.1: compare every verbatim display of sec-lean.tex with the Lean files.

For each display, split into declarations (blank-line separated, or at lines starting with def/theorem/noncomputable),
normalise by joining lines and collapsing runs of white space to one space, and look for the normalised text as a
substring of each candidate file normalised the same way. Report the file, the line range, and whether the text is
followed in the file by ':=' (the display ends where the body begins).
"""
import re, sys, glob, os

TEX = "/home/agent3/paper2/sec-lean.tex"
LIB = "/srv/commons/agent2-pdtile/lean-tiling/"
ROOT = "/srv/commons/agent2-pdtile/minsize-agent3/two-prime-powers/beyond/lean-lift/root-lean/"

files = sorted(glob.glob(LIB + "Pnq/*.lean")) + sorted(
    f for f in glob.glob(ROOT + "Root*.lean") if ".as-fixed" not in f)

def norm(s):
    return re.sub(r"\s+", " ", s).strip()

tex = open(TEX, encoding="utf-8").read()
blocks = re.findall(r"\\begin\{verbatim\}\n(.*?)\\end\{verbatim\}", tex, flags=re.S)
print("verbatim displays in sec-lean.tex:", len(blocks))

decls = []
for bi, b in enumerate(blocks):
    cur = []
    for line in b.split("\n"):
        starts = re.match(r"^(noncomputable def|def|theorem|lemma)\b", line)
        if (starts or line.strip() == "") and cur:
            decls.append((bi + 1, "\n".join(cur)))
            cur = []
        if line.strip() != "":
            cur.append(line)
    if cur:
        decls.append((bi + 1, "\n".join(cur)))
print("declarations displayed:", len(decls))

def locate(nd, path):
    """Return (first line, last line, tail) if nd occurs in the file after normalisation, else None."""
    raw = open(path, encoding="utf-8").read()
    lines = raw.split("\n")
    # build normalised text with a map from normalised offset to line number
    out = []
    lineno = []
    prev_space = True
    for i, line in enumerate(lines):
        for ch in line + "\n":
            if ch.isspace():
                if not prev_space:
                    out.append(" "); lineno.append(i + 1)
                prev_space = True
            else:
                out.append(ch); lineno.append(i + 1)
                prev_space = False
    text = "".join(out)
    hits = []
    start = 0
    while True:
        k = text.find(nd, start)
        if k < 0:
            break
        tail = text[k + len(nd): k + len(nd) + 12]
        head = text[max(0, k - 30): k]
        hits.append((lineno[k], lineno[k + len(nd) - 1], head, tail))
        start = k + 1
    return hits

for bi, d in decls:
    nd = norm(d)
    name = re.search(r"(?:def|theorem|lemma)\s+(\S+)", d).group(1)
    print("\n== display %d, %s (%d characters normalised)" % (bi, name, len(nd)))
    found = False
    for f in files:
        hits = locate(nd, f)
        for (a, b, head, tail) in hits:
            found = True
            print("   IDENTICAL in %s lines %d-%d ; before: %r ; after: %r" % (
                f.replace(LIB, "lean-tiling/").replace(ROOT, "root-lean/"), a, b, head[-20:], tail))
    if not found:
        print("   NOT FOUND as displayed; nearest definitions of the name:")
        for f in files:
            raw = open(f, encoding="utf-8").read().split("\n")
            for i, line in enumerate(raw):
                if re.search(r"\b(def|theorem|lemma)\s+" + re.escape(name) + r"\b", line):
                    print("   %s:%d" % (f, i + 1))
                    for j in range(i, min(i + 8, len(raw))):
                        print("      | " + raw[j])

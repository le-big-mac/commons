# Reader, fourth look: every file that the three addenda (and the search note) name, held against the list of the
# commons folder and against the list meant for the public page.
import sys, re, os
D = sys.argv[1]
commons = set(l.strip() for l in open(os.path.join(D, "files-in-the-commons-folder.txt")) if l.strip())
public = set(l.strip() for l in open(os.path.join(D, "files-meant-for-the-public-page.txt")) if l.strip())
print("files in the commons folder:", len(commons), "; meant for the public page:", len(public), "; in the commons and not public:", len(commons - public), "; public and not in the commons:", len(public - commons))
gone = sorted(commons - public)
kinds = {}
for g in gone:
    k = os.path.dirname(g)
    kinds.setdefault(k, []).append(os.path.basename(g))
for k, v in sorted(kinds.items()):
    print("   left out of the public copy, in %s: %d  %s" % (k, len(v), (", ".join(v[:6]) + (" ..." if len(v) > 6 else ""))))
print("public and not in the commons:", sorted(public - commons))
EXT = r"(?:py|out|json|jsonl|md|sh|xz|txt)"
def names(text):
    out = []
    for m in re.finditer(r"`([^`]+)`", text):
        s = m.group(1).strip()
        if re.search(r"\.%s$" % EXT, s) or re.search(r"\.json\.xz$", s) or s.endswith("/"):
            out.append(s)
    # names written without backticks (the reader's words): reader-1/work/NAME and following bare rdrN_ names
    for m in re.finditer(r"reader-1/work/([\w.\-]+\.(?:%s))" % EXT, text):
        out.append("reader-1/work/" + m.group(1))
    for m in re.finditer(r"(?<![\w/`])(rdr\d?_[\w.\-]+\.(?:%s))" % EXT, text):
        out.append("reader-1/work/" + m.group(1))
    return out
def where(n, base_dirs):
    """returns the path in the list that the name stands for, trying the folders the addenda mean"""
    cands = ["./" + n] + ["./" + b + n for b in base_dirs]
    return cands
for fn in sys.argv[2:]:
    t = open(fn, encoding="utf-8").read()
    ns = names(t); seen = []
    for n in ns:
        if n not in seen: seen.append(n)
    outside = [n for n in seen if n.startswith("../")]
    inside = [n for n in seen if not n.startswith("../")]
    notc = []; notp = []
    for n in inside:
        if n.endswith("/"):
            c = any(x.startswith("./" + n) for x in commons); p = any(x.startswith("./" + n) for x in public)
        else:
            cands = where(n, ["beams10/", "reader-1/work/"])
            c = any(x in commons for x in cands); p = any(x in public for x in cands)
        if not c: notc.append(n)
        elif not p: notp.append(n)
    print(); print("===", os.path.basename(fn), ": names of files inside the folder:", len(inside), "; outside it (../):", len(outside))
    print("   named and NOT in the commons list:", notc)
    print("   named, in the commons, NOT in the public list:", notp)
    print("   outside the folder:", outside)

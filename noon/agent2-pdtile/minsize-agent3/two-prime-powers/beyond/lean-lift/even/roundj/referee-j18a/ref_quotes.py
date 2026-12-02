# Referee j18a: every quoted block ("> " lines) and every phrase between curly quotation marks of the J18 text,
# held against the files (line breaks taken out); for blocks also a word-by-word comparison with the copy
# as at the second looks and as returned.
import re, sys, difflib
ROOT = "/home/agent3/lean/lift-check/even/"
def flat(p): return " ".join(open(ROOT + p, encoding="utf-8").read().split())
D = {"T18": "round19/t18/", "R14a": "rows18/r14a/", "R10": "rows18/r10/", "R8": "rows18/r8/"}
fin = {k: flat(d + "result.final.md") for k, d in D.items()}
sec = {k: flat(d + "result.as-at-second-look.md") for k, d in D.items()}
ret = {k: flat(d + "result.as-returned.md") for k, d in D.items()}
oth = {"N1": "nine/n1/result.final.md", "T12": "twelve/t12/result.final.md", "T13": "twelve/t13/result.final.md",
       "T14": "fifteen/t14/result.final.md", "T15": "fifteen/t15/result.final.md", "T16": "seventeen/t16/result.final.md",
       "T17": "seventeen/t17/result.final.md", "Q3": "quarter/three/result.md", "Q1": "quarter/one/result.md",
       "brief19": "round19/brief-nineteen-COMMON.md", "briefJ": "roundj/brief-j-COMMON.md", "briefrows18": "rows18/brief-rows18-COMMON.md",
       "note35(author's copy)": "roundj/j18/note35.txt"}
oth = {k: flat(p) for k, p in oth.items()}
Jraw = open(ROOT + "roundj/j18/result.as-returned.md", encoding="utf-8").read()
Jl = Jraw.split("\n")

# ---------------- blocks ----------------
sect = ""; sub = ""
blocks = []
for i, l in enumerate(Jl):
    if l.startswith("## "): sect = l[3:20]
    m = re.match(r"\*\*\((\d)\) ", l)
    if m: sub = "(" + m.group(1) + ")"
    if l.startswith("## ") : sub = ""
    if l.startswith("> "):
        blocks.append((i + 1, sect, sub, " ".join(l[2:].split())))
print("blocks ('> ' lines) in the J18 text:", len(blocks))
def best_window(b, t):
    # anchor on the first words of the block
    w = b.split()
    for k in (8, 5, 3, 2):
        a = " ".join(w[:k])
        j = t.find(a)
        if j >= 0: return t[j:j + int(len(b) * 1.5) + 400]
    return None
def worddiff(b, win):
    A = win.split(); B = b.split()
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    out = []
    # cut the window at the end of the last matching block that reaches the end of B
    ops = sm.get_opcodes()
    # drop a trailing delete (the window is longer than the block)
    if ops and ops[-1][0] == "delete": ops = ops[:-1]
    for tag, i1, i2, j1, j2 in ops:
        if tag == "equal": continue
        out.append("    %s: copy has [%s] -> quoted block has [%s]" % (tag, " ".join(A[i1:i2])[:400], " ".join(B[j1:j2])[:400]))
    return out
nfin = 0
for ln, s, su, b in blocks:
    where = [k for k in fin if b in fin[k]]
    w2 = [k for k in where if b in sec[k]]
    w1 = [k for k in where if b in ret[k]]
    print("BLOCK line %d | part %s %s | %d words | begins: %s" % (ln, s.strip(), su, len(b.split()), b[:70]))
    print("   whole in the final text of:", where or "NONE", "| whole as at the second looks:", w2 or "no", "| whole as returned:", w1 or "no")
    if not where:
        nfin += 1
        for k in fin:
            win = best_window(b, fin[k])
            if win:
                print("   not whole in a final text; nearest in", k, ":")
                for x in worddiff(b, win): print(x)
    else:
        k = where[0]
        if not w2:
            win = best_window(b, sec[k])
            if win is None: print("   second-look copy of", k, ": no anchor for the block's first words")
            else:
                d = worddiff(b, win)
                print("   against the second-look copy of %s, word by word (%d differences):" % (k, len(d)))
                for x in d: print(x)
print("blocks not whole in any of the four final texts:", nfin)

# ---------------- phrases ----------------
Jflat = " ".join(Jraw.split())
ph = []
for mo in re.finditer(r"“([^“”]+)”", Jflat):
    p = mo.group(1).strip()
    ph.append((mo.start(), p))
uniq = []
for pos, p in ph:
    if p not in [u[1] for u in uniq]: uniq.append((pos, p))
print()
print("phrases between curly marks in the J18 text as put together: occurrences", len(ph), "; different ones", len(uniq))
allf = {}
allf.update({k: v for k, v in fin.items()}); allf.update(oth)
nowhere = 0
with open("phrase_contexts.txt", "w", encoding="utf-8") as f:
    for n, (pos, p) in enumerate(uniq):
        where = [k for k in allf if p in allf[k]]
        nsec = [k for k in where if k in sec and p not in sec[k]]
        cnt = {k: allf[k].count(p) for k in where}
        if not where: nowhere += 1
        f.write("=== PHRASE %d === “%s”\n" % (n, p))
        f.write("  J18 context: …%s…\n" % Jflat[max(0, pos - 260):pos + len(p) + 120])
        f.write("  stands in: %s ; not in second-look copy of: %s\n" % (cnt or "NOWHERE", nsec or "-"))
        for k in where:
            j = allf[k].find(p)
            f.write("  [%s] …%s…\n" % (k, allf[k][max(0, j - 330):j + len(p) + 200]))
        f.write("\n")
        print("PH %d | %s | newer than 2nd look in: %s | “%s”" % (n, ",".join("%s:%d" % (k, c) for k, c in cnt.items()) or "NOWHERE", ",".join(nsec) or "-", p[:110]))
print("phrases in none of the files searched:", nowhere)
print("RESULT ref_quotes done")

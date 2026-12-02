# Referee j18a: the paragraphs of T18's part 1 that carry the 33 rows, final text against the copy as at the
# second looks, word by word, in both directions (what was put in AND what was taken out).
import difflib, re
ROOT = "/home/agent3/lean/lift-check/even/round19/t18/"
F = open(ROOT + "result.final.md", encoding="utf-8").read().split("\n")
S = open(ROOT + "result.as-at-second-look.md", encoding="utf-8").read().split("\n")
R = open(ROOT + "result.as-returned.md", encoding="utf-8").read().split("\n")
def para(L, start):
    c = [l for l in L if l.startswith(start)]
    return c
heads = ["**Lemma 15s", "**Lemma L153", "**Lemma P106", "**Lemma P88", "**Rules for the rows", "- (R0)", "- (R1)", "- (R2)", "- (R3)", "- (R4)", "- (R5)", "- (R6)",
         "**Theorem A18", "So **every multiset of eighteen elements", "**Corollary B18", "**Lemma N18", "- (b) if |N_5", "- (c) always", "- (d) if 168", "- (5) |N_5", "**Fact E "]
for h in heads:
    a = para(F, h); b = para(S, h); c = para(R, h)
    if len(a) != 1 or len(b) != 1:
        print("PARAGRAPH %-28s: lines in final %d, in second-look copy %d, as returned %d" % (h, len(a), len(b), len(c))); 
        if len(a) != 1 or len(b) != 1: continue
    A = b[0].split(); B = a[0].split()
    same_ret = (len(c) == 1 and c[0] == a[0])
    if A == B:
        print("PARAGRAPH %-28s: the same in the copy as at the second looks (%d words); same as returned: %s" % (h, len(B), same_ret)); continue
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    print("PARAGRAPH %-28s: DIFFERENT from the copy as at the second looks:" % h)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal": continue
        print("    %s | second look: [%s] | final: [%s]" % (tag, " ".join(A[i1:i2])[:700], " ".join(B[j1:j2])[:700]))
# the table
def tab(L):
    i0 = next(i for i, l in enumerate(L) if l.startswith("| 3-split | equal sums |"))
    out = []; i = i0 + 2
    while L[i].startswith("|"): out.append(L[i]); i += 1
    return out
tf, ts, tr = tab(F), tab(S), tab(R)
print("table lines: final %d, second look %d, as returned %d; final == second look: %s; lines differing from as returned: %s"
      % (len(tf), len(ts), len(tr), tf == ts, [a.split("|")[1].strip() for a, b in zip(tf, tr) if a != b]))

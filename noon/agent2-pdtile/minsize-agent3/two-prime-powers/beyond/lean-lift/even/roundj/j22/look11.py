# Look-ups for the last replacements: T21 (four places), R18b's theorem, R16a's head of added statements, T20's Remark 18 to its end.
import re
EVEN = "/home/agent3/lean/lift-check/even/"
def flat(p):
    return re.sub(r"\s+", " ", open(EVEN + p, encoding="utf-8").read())
def show(name, t, pat, before=0, after=700, maxn=3, regex=False):
    ms = list(re.finditer(pat if regex else re.escape(pat), t))
    print("=== %s :: %s :: %d hit(s)" % (name, pat[:80], len(ms)))
    for m in ms[:maxn]:
        print("   …%s…" % t[max(0, m.start() - before):m.start() + after])
    print()
T21 = flat("round21/t21/result.final.md")
print("T21: stems:", {s: len(re.findall(re.escape(s), T21)) for s in ["β(18)", "b(18)", "O(18)", "57604", "8984", "14401/65536", "β(20)", "219190", "34434", "as the brief gives"]})
show("T21", T21, "as the brief gives it", 250, 450, 3)
show("T21", T21, r"\*\*[^*]{0,12}Lemma S21[^*]{0,120}\*\* \*Given", 0, 900, 2, regex=True)
show("T21", T21, r"\*\*[^*]{0,12}Lemma B21[^*]{0,120}\*\* \*Given", 0, 900, 2, regex=True)
show("T21", T21, "(18,3)", 150, 250, 6)
T22 = flat("round22/t22/result.final.md")
show("T22", T22, "From T21:", 0, 200, 1)
show("T22", T22, "T21's Lemma B21", 150, 150, 6)
R18b = flat("round22/r18b/result.final.md")
show("R18b", R18b, r"\*\*[^*]{0,12}Theorem R22 [^*]{0,160}\*\* \*Given", 0, 1900, 1, regex=True)
k = R18b.index("## 0. In short")
print("R18b part 0, its first 900 characters:", R18b[k:k + 900])
print()
R16a = flat("round20/r16a/result.final.md")
show("R16a", R16a, "Read since at the second looks: each statement by the referee who drew it", 300, 300, 2)
for nm in ["result.final.md", "result.as-at-second-look.md"]:
    t = flat("round20/t20/" + nm)
    s = "And with 752 and 928 in place of 816 and 976, T18's rows (8,8,2) and (10,6,2) would read 8594 and 8860 in place of 8722 and 8956 (both were closed; T18 is final and is not changed by this)."
    k = t.index("**Remark 18 (")
    print("T20 %s: the sentence on T18's rows stands %d time(s); follows 'need neither.' directly: %s; follows the old sentence directly: %s" % (
        nm, t.count(s), "need neither. " + s in t, "nor the brief's line. " + s in t))

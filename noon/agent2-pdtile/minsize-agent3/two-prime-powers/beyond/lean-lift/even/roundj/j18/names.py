# Checks (c) and (d) (role J18): the shared words by their definitions as they stand, and who names whom.
import re, json
ROOT = "/home/agent3/lean/lift-check/even/"
F = {"T18": "round19/t18/result.final.md", "R14a": "rows18/r14a/result.final.md",
     "R10": "rows18/r10/result.final.md", "R8": "rows18/r8/result.final.md"}
flat = {k: " ".join(open(ROOT + p, encoding="utf-8").read().split()) for k, p in F.items()}
N1 = " ".join(open(ROOT + "nine/n1/result.final.md", encoding="utf-8").read().split())

print("(d) WHO NAMES WHOM")
# the stems of the four roles and of the fifth (R14b), as words: T18; R14a; R14b; R10; R8 (the role, not
# "Theorem R8", "Remark R8′", "Remark R8″", which are statements of R8's own text and of nothing else)
stems = {"T18": r"\bT18\b", "R14a": r"\bR14a\b|\br14a\b", "R14b": r"\bR14b\b|\br14b\b", "R10": r"\bR10\b|\br10\b(?!a|b)",
         "R8": r"(?<!Theorem )(?<!Remark )(?<!Lemma )\bR8\b(?![′″])|\br8\b(?!a|b)", "rows18": r"rows18"}
given_pat = re.compile(r"\*Given:(?:[^*]|\*\*)*\*")
print("| in the final text of | stem | hits in the whole text | hits inside the 'Given' lines of its statements (%s) | hits inside its 'Given' list of part 1 |" % "the italic spans that begin with *Given:")
print("|---|---|---|---|---|")
tab = {}
for k in F:
    t = flat[k]
    givens = given_pat.findall(t)
    # the block "**Given** (by name and place ...)" of part 1, up to the first numbered statement after it
    a = t.index("**Given** (by name and place")
    mo = re.search(r" \*\*(?:Tool 1 |Three small facts|1\. Fact O |Statement N14⁺⁺ )", t[a:]); assert mo, k
    glist = t[a:a + mo.start()]
    for s, pat in stems.items():
        if s == k: continue
        n_all = len(re.findall(pat, t))
        n_giv = sum(len(re.findall(pat, g)) for g in givens)
        n_list = len(re.findall(pat, glist))
        tab[(k, s)] = (n_all, n_giv, n_list)
        print("| %s | %s | %d | %d (of %d 'Given' lines) | %d |" % (k, s, n_all, n_giv, len(givens), n_list))
# the role stems R14a, R14b, R10, R8 and "rows18" in T18:
t18_names_rows = sum(tab[("T18", s)][0] for s in ("R14a", "R14b", "R10", "R8", "rows18"))
print("    T18's final text names a role or the folder of the round on the rows:", t18_names_rows, "times")
for k in ("R14a", "R10", "R8"):
    oth = [s for s in ("R14a", "R14b", "R10", "R8") if s != k]
    print("    %s: in its 'Given' lines and list the other row roles are named %d times; in the whole text: %s" %
          (k, sum(tab[(k, s)][1] + tab[(k, s)][2] for s in oth), ", ".join("%s %d" % (s, tab[(k, s)][0]) for s in oth)))
    for s in oth:
        pat = stems[s]
        for mo in list(re.finditer(pat, flat[k]))[:3]:
            print("       ", s, "in", k, ":", flat[k][max(0, mo.start() - 110):mo.end() + 110])

print()
print("(c) THE SHARED WORDS")
# the 3-split: who writes it out
for k in F:
    t = flat[k]
    print("   %s: '3-split' %d times, 'first split' %d times; written out (searched: 'least j', 'meets more than one class modulo', 'sizes of the classes', 'largest first'): %s" %
          (k, t.count("3-split"), t.count("first split"),
           [t.count(x) for x in ("least j", "meets more than one class modulo", "sizes of the classes", "largest first")]))
a = N1.index("- *The 3-split.*"); b = N1.index(" - *T", a + 5)
print("   N1's definition (cut): >", N1[a:b])
defs = [("words", r"\*\*Setting and words\.\*\*.{0,900}"),]
for k in F:
    t = flat[k]
    mo = re.search(r"\*\*Setting and words\.\*\*", t)
    seg = t[mo.start():mo.start() + 1500]
    print("   %s, 'Setting and words' (cut, its first 700 characters): > %s" % (k, seg[:700]))
phr = {"N′": "N′(A) = N(A) \\ F_0(A)", "N": "N(A) = the signings of A bad at some e prime to 3 (e = 1 included)",
       "II, III": "II(B) = bad at some d with 3^(j_0) ∥ d, III(B) = bad at some d with 3^(j_0+1) | d",
       "F_0": "F_0(A) = \"the signs add up to 0\""}
for name, p in phr.items():
    print("   the phrase for %s, %r: T18 %d, R14a %d, R10 %d, R8 %d" % (name, p, *[flat[k].count(p) for k in F]))
for k, pats in {"T18": [r"S′ is the set of the signings of II outside F_0 whose three sums are not all equal", r"E = \"the three class sums are equal and not 0\""],
                "R14a": [r"\*\*S′\*\* = the other signings of II\(B\) \\ F_0\(B\) \(T18's S′\)", r"\*\*T\*\* = the signings of II\(B\) \\ F_0\(B\) with σ\(C\) = σ\(P\) = σ\(P′\)"],
                "R10": [r"\*\*S′\*\* = the signings of II\(B\) outside F_0\(B\) whose three class sums are not all equal \(T18's \(R4\)\)", r"\*\*E\*\* = the signings with σ\(C\) = σ\(Y\) = σ\(Z\) ≠ 0"],
                "R8": [r"\*\*S′\*\* = the signings of II\(B\) outside F_0\(B\) whose three sums σ\(X\), σ\(Y\), σ\(Z\) are not all equal \(T18's Rule \(R4\)\)", r"\*\*E\*\* = the signings with σ\(X\) = σ\(Y\) = σ\(Z\) ≠ 0"]}.items():
    for p in pats:
        print("   %s has %r: %d" % (k, p, len(re.findall(p, flat[k]))))
for k in F:
    t = flat[k]
    print("   %s: 'closed' with 8984 beside it (within 60 characters): %d; 'heavy': %d; 'on an odd modulus': %d; 'n odd': %d" %
          (k, len(re.findall(r"closed.{0,60}8984|8984.{0,60}closed", t)), t.count("heavy"), t.count("on an odd modulus"), t.count("n odd")))
print("RESULT names: tables for (c) and (d) printed")

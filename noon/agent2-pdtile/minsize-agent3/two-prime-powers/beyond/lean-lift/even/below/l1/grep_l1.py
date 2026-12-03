# grep_l1.py : searches of the named texts for the stems of what this text would call its own (line breaks taken out).
import re
files = {
 "R": "/home/agent3/lean/lift-check/even/below/r/result.final.md",
 "R3": "/home/agent3/lean/lift-check/even/root/three/result.md",
 "R1": "/home/agent3/lean/lift-check/even/root/one/result.md",
 "plan": "/home/agent3/lean/lift-check/even/below/plan-tail/plan-tail.md",
}
stems = ["mod 6", "modulo 6", "±1 (mod", "C(2τ", "4^⌊", "⌈r/2⌉", "ceil", "Vandermonde", "Wallis", "h + 1/2", "k + 1/2", "+ 1/2)", "sin^", "∫",
         "2κ⁺ − 3", "need(e) ≤ 2", "need(e) ≥ κ", "convex", "chord", "h·f(h)²", "h·g(h)²", "j·g(j)", "increases, the quotient",
         "κ > m/4", "m/4", "(1 − x)", "1/r", "/r for", "0.85", "0.1901", "0.7934", "0.79", "prime to 3", "without the prime 3", "prime 3 left out",
         "Lemma W", "sign-four", "(Q6)", "A(t)", "0.5783", "falls with r", "fall with r", "does not rise", "not rising", "R(m+2", "R(m, t)", "R(m,t)",
         "√((m+1)/(m−t))", "(m+1)/(m−t)", "Z(y+z)", "c_a·c_b", "one prime iff", "prime power iff"]
for name, path in files.items():
    txt = open(path).read()
    flat = re.sub(r"\s+", " ", txt)
    for st in stems:
        n = flat.count(st)
        if n:
            i = flat.index(st)
            print("%-4s %-28s %3d  ...%s..." % (name, st, n, flat[max(0, i - 70):i + 90]))

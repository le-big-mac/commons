# The chain by which the four texts take the 3-split (role J18, after the reports: referee j18a's change 8,
# referee j18b's change 5): the sentences of the settings, each cut from its text and asserted to stand there.
ROOT = "/home/agent3/lean/lift-check/even/"
def flat(p): return " ".join(open(ROOT + p, encoding="utf-8").read().split())
steps = [
 ("T18", "round19/t18/result.final.md", ["Words as T16 and T17 use them:", "the 3-split, the split level j_0 and the classes of B modulo 3^(j_0)"]),
 ("R14a", "rows18/r14a/result.final.md", ["all words as in T18 (its final text), T16 and T14:", "the 3-split, the split level and the classes"]),
 ("R10", "rows18/r10/result.final.md", ["Words as in T18 (as returned), part 1:"]),
 ("R8", "rows18/r8/result.final.md", ["the 3-split, the split level j_0, II(B), III(B), σ(C), v_3(d): as T18 and T16 use them"]),
 ("T16", "seventeen/t16/result.final.md", ["I use their words as T14 does:", "the 3-split, the split level j_0 and the classes of B modulo 3^(j_0)"]),
 ("T17", "seventeen/t17/result.final.md", ["From N1 (`nine/n1/result.final.md`): the 3-split with its split level j_0"]),
 ("T14", "fifteen/t14/result.final.md", ["I use their words as T12 does:", "the 3-split, the split level j_0 and the classes of B modulo 3^(j_0)"]),
 ("T12", "twelve/t12/result.final.md", ["and **N1** for the first of this morning's texts (`nine/n1/result.final.md`), and use their words:", "the 3-split, the split level j_0 and the classes C_0, C_1, C_2 of B modulo 3^(j_0)", "(both empty for the 3-split (m))"]),
 ("N1", "nine/n1/result.final.md", ["let j_0 ≥ 1 be the least j such that B meets more than one class modulo 3^j (the *split level*); the 3-split of B is the list of the sizes of the classes of B modulo 3^(j_0), largest first.", "If B lies in one class modulo 3^a the 3-split is (m)."]),
]
print("| text | the sentences of its setting on the 3-split (each stands in the text: asserted) |")
print("|---|---|")
for name, path, ph in steps:
    t = flat(path)
    for x in ph: assert t.count(x) >= 1, (name, x)
    print("| %s | %s |" % (name, " … ".join("“%s”" % x for x in ph)))
print("RESULT chain: T18 to T16 and T17; T16 to T14; T14 to T12; T12 and T17 to N1; N1 has the definition; R14a, R10, R8 to T18 (and T16, T14). Every sentence stands in its text; that no text of the chain words the 3-split otherwise was not searched beyond these sentences")

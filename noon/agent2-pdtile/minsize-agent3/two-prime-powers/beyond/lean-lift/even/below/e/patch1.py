"""One-off edits of quote_e.py and build_e.py (kept as a record of what was changed)."""
p = "quote_e.py"; s = open(p, encoding="utf-8").read()
mark = 'print("RESULT quotations cut:"'
add = '''cut("r_4os", "R", "for the clause (os): Statement 2 with (O6), Remark O7 (with Remark F4), and the numbers b(r), os(r) of T24's \\"Given\\"")
cut("r_os_any", "R", "Any two such bounds serve:", "the smaller for each size.")
'''
assert s.count(mark) == 1
if "r_4os" not in s:
    s = s.replace(mark, add + mark)
old = '''for c in checks:
    print("RESULT", c[0], ":", c[1])'''
new = '''for c in checks:
    print("RESULT", c[0], ":", c[1])
Q["chk_N_sentence"] = f"{inst in ta} for text a, {inst in tb} for text b"
Q["chk_N_bound"] = f"{bound in ta} for text a, {bound in tb} for text b"'''
assert s.count(old) == 1; s = s.replace(old, new)
old = 'with open("quotes_e.json", "w", encoding="utf-8") as f:'
new = '''def after6(key):
    t = T[key]; i = t.index("**Statement 6 (Lemma Uo).**")
    a = t.index("- (ii) **U(r)/M(r) ≤ ū(r) := 0.190110 + 0.85/r**", i); b = t.index("0.822/r;", a)
    return t[a:b + 8]
Q["l1_6ii_same"] = str(after6("L1r") == after6("L1") and T["L1r"].count("Let r be odd, r ≥ 201. Then:") == T["L1"].count("Let r be odd, r ≥ 201. Then:") == 1)
print("RESULT L1 6 (ii), the line itself after the head of Statement 6, as returned against final:", Q["l1_6ii_same"])
Q["same_T200_Io"] = str(same("T200r", "T200", "Let n be odd. **(a)** For every even m with 26 ≤ m ≤ 200 every multiset of m elements of Z_n has at most X°(m) bad signings", "word for word, with NP°.")[0])
Q["same_T200_Is"] = str(same("T200r", "T200", "**(b)** For r = 18, 20, 22, 24 every multiset of r elements of Z_n has at most b(r) =", "so no half has a remainder.")[0])
Q["same_N_a"] = str(same("Nr", "N", "Then for every even m ≥ m₀, every odd n and every multiset B of m elements of Z_n:", "ν°(1002) < 0.015667.**")[0])
Q["same_L1_2b"] = str(same("L1r", "L1", "- (b) For even m ≥ 2: √(2/(π(m+1))) < c_m < √(2/(πm));", "> 0.253314.")[0])
Q["ncuts"] = str(sum(1 for k in Q if not k.startswith(("chk_", "same_", "search_", "c_", "facts_", "beta_", "n_def_vs", "l1_6ii_same"))))
with open("quotes_e.json", "w", encoding="utf-8") as f:'''
assert s.count(old) == 1; s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)

p = "build_e.py"; s = open(p, encoding="utf-8").read()
old = 'out = re.sub(r"\\{\\{q:([A-Za-z0-9_]+)\\}\\}", rq, src)'
new = '''TX = dict(R="below/r/result.final.md", T200="below/t200/result.final.md", N="below/n1/result.final.md",
          L1="below/l1/result.final.md", T24="round24e/t24/result.final.md", T26="below/t26/result.final.md",
          R3="root/three/result.md", L2a="below/l2a/result.as-returned.md", L2b="below/l2b/result.as-returned.md",
          BRIEF="below/brief-below-e.md")
FT = {}
def rf(m):
    key, frag = m.group(1), m.group(2)
    if key.startswith("T:"):
        k = key[2:]
        if k not in FT:
            FT[k] = flat(EV + TX[k])
        ok = re.sub(r"\\s+", " ", frag) in FT[k]
    else:
        ok = key in Q and frag in str(Q[key])
    if not ok:
        missing.append("f:" + key + "|" + frag[:40])
    return frag
out = re.sub(r"\\{\\{f:([A-Za-z0-9_:]+)\\|(.+?)\\}\\}", rf, src)
out = re.sub(r"\\{\\{q:([A-Za-z0-9_]+)\\}\\}", rq, out)'''
assert s.count(old) == 1, s.count(old); s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("RESULT patch1 done")

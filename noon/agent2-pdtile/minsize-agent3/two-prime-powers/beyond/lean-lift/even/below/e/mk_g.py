"""Makes quote_g.py, arith_g.py, build_g.py and text_g.src.md from those of the revision (which stay untouched),
with edits_g.txt (the edits of the text) and append_g.md (the second list of part 7). One-off."""
import re
def rep(s, old, new, n=1):
    assert s.count(old) == n, (old[:70], s.count(old)); return s.replace(old, new)
# ---- quote_g.py
s = open("quote_f.py", encoding="utf-8").read()
s = rep(s, 'MSG=EV + "below/message-e-after-referees.txt",',
        'MSG=EV + "below/message-e-after-referees.txt", MSG2=EV + "below/message-e-last.txt", EB2=EV + "below/report-referee-eb-2.md", EA2=EV + "below/report-referee-ea-2.md", AA2=EV + "below/report-referee-l2aa-2.md", BA2=EV + "below/report-referee-l2ba-2.md",')
s = s.replace('"quotes_f.json"', '"quotes_g.json"')
mark = 'print("RESULT quotations cut:"'
add = r'''cut("l2a_U12", "L2a", "For every size r ≥ 1, table and hypothesis numbers alike: (U1) O(r) ≤ Z(r)/4 (r even), so b(r) ≤ (5/4)·Z(r); (U2) b(r) ≤ (4/5)·M(r) (r odd)")
cut("l2b_theta", "L2b", "θ\\* := the largest b_s/Z(s) over the even s ≤ 200 and 5/4:", "above 200: 3/4)")
cut("br_beta_full", "BR", "So with β(m) := the supremum,", "at least 1 − 2·β(m).")
cut("br_then", "BR", "(Then on every Z_n at least 1 − 2C/√m of the signings are good: the share of good signings tends to 1 as the multiset grows, uniformly.)")
cut("br_Q_full", "BR", "**Theorem Q** (last night;", "for even m ≥ 10.")
cut("r_single", "R", "*A single element* has no bad signing (its sum is ± a root of unity)")
cut("r_F4_head", "R", "**Remark F4 (four elements). ADDED AFTER THE REPORTS:", "line by line and counted.**")
cut("aa2_N", "AA2", "The N′ clause is right: N's words stand once in its final text, and a signing of sum other than 0 is not bad at 1.")
cut("ba2_N", "BA2", "**(G3), N′:** right.", "so the two sets are the same.")
cut("msg2_ea", "MSG2", "\"The joining still stands in my part,", "from the two final files.\"")
cut("msg2_eb", "MSG2", "\"The revised text stands in my part.", "none touches a statement.\"")
cut("msg2_short", "MSG2", "Each second look was short:", "after the referees were asked")
cut("l2b_prog", "L2b", "three parts by programs of my own in exact integers and fractions")
cut("l1_rise", "L1", "h·g(h)² rises strictly with h")
cut("r3_b5", "R3", "Ψ(5) = β(5) = 1/4: Theorem 1 is attained there, at m = 5 by {0, 6, 12, 13, 14} on Z_15")
cut("eb2_18", "EB2", "the sizes 18 to 24 need T200's (1), of (2) R's Statement 2 with Remark O7, and (4), but neither R's Statement 3 nor sa")
cut("eb2_thr", "EB2", "the bound (5/4)·c_m·√m stays below 0.997355 up to m = 355688 and is at or above it at m = 355690")
cut("eb2_seven", "EB2", "From below, my counts meet 8 at five elements (Z_15); at seven they reach 26 (Z_15) and 22 (Z_21), not 28.")
Q["u_in_3o"] = str(len(re.findall(r"(?<![°\w])U\(m\)", Q.get("t200_3o_full", "X"))))
Q["inp_in_bgiven"] = str(Q.get("l2b_given", "").count("inputs200"))
'''
s = rep(s, mark, add + mark)
open("quote_g.py", "w", encoding="utf-8").write(s)
# ---- arith_g.py
a = open("arith_f.py", encoding="utf-8").read()
old = 'with open("arith_f.json", "w", encoding="utf-8") as f:'
new = r'''# ---- added for the last replacements
eb2 = flat(EV + "below/report-referee-eb-2.md")
lo, hi = (int(x) for x in one(r"up to m = (\d+) and is at or above it at m = (\d+)", eb2, "thr"))
c355 = [m for m in range(1, 201) if not allb[m] ** 2 * m * 10 ** 12 < 997355 ** 2 * 4 ** m]
def below(m, c):
    Zm = comb(m, m // 2)
    return 25 * Zm * Zm * m * 10 ** 12 < 16 * c * c * (1 << (2 * m))
br = flat(EV + "root/brief-root.md")
qv = [F(x.strip()) for x in one(r"β\(3\), …, β\(8\) = ([0-9/, ]+);", br, "Q values").split(",")]
out["rev2"] = dict(thr_lo=lo, thr_hi=hi, thr_lo_below=below(lo, 997355), thr_hi_below=below(hi, 997355),
                   thr_hi_below_356=below(hi, 997356), c355_fail=c355, hi_minus_lo=hi - lo,
                   tq_equal=(len(qv) == 6 and all(qv[i] == F(small[3 + i], 2 ** (3 + i)) for i in range(6))),
                   b1_is_0=small[1] == 0)
for k, v in out["rev2"].items():
    print("RESULT rev2", k, ":", v)
with open("arith_g.json", "w", encoding="utf-8") as f:'''
a = rep(a, old, new)
a = rep(a, 'print("RESULT arith_f.py done")', 'print("RESULT arith_g.py done")')
open("arith_g.py", "w", encoding="utf-8").write(a)
# ---- build_g.py
b = open("build_f.py", encoding="utf-8").read()
b = rep(b, '"quotes_f.json"', '"quotes_g.json"'); b = rep(b, '"arith_f.json"', '"arith_g.json"'); b = rep(b, '"text_f.src.md"', '"text_g.src.md"')
b = rep(b, 'MSG="below/message-e-after-referees.txt",', 'MSG="below/message-e-after-referees.txt", MSG2="below/message-e-last.txt", EB2="below/report-referee-eb-2.md", EA2="below/report-referee-ea-2.md",')
open("build_g.py", "w", encoding="utf-8").write(b)
# ---- text_g.src.md
t = open("text_f.src.md", encoding="utf-8").read()
ed = open("edits_g.txt", encoding="utf-8").read()
pairs = re.findall(r"@@OLD\n(.*?)\n@@NEW\n(.*?)\n@@END", ed, flags=re.S)
bad = []
for old, new in pairs:
    if t.count(old) != 1:
        bad.append((old[:70], t.count(old)))
    else:
        t = t.replace(old, new)
t = t.rstrip("\n") + "\n" + open("append_g.md", encoding="utf-8").read()
open("text_g.src.md", "w", encoding="utf-8").write(t)
print("RESULT mk_g: edits", len(pairs), "; not applied:", bad)

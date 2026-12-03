"""Makes quote_f.py and arith_f.py from quote_e.py and arith_e.py (which stay untouched): Theorem L from its
final files, further cuts, further arithmetic. One-off."""
s = open("quote_e.py", encoding="utf-8").read()
def rep(s, old, new, n=1):
    assert s.count(old) == n, (old[:70], s.count(old)); return s.replace(old, new)
s = rep(s, 'L2a=EV + "below/l2a/result.as-returned.md",', 'L2a=EV + "below/l2a/result.final.md", L2ar=EV + "below/l2a/result.as-returned.md",')
s = rep(s, 'L2b=EV + "below/l2b/result.as-returned.md",', 'L2b=EV + "below/l2b/result.final.md", L2br=EV + "below/l2b/result.as-returned.md",')
s = rep(s, 'SA=EV + "below/sa/result.final.md",', 'SA=EV + "below/sa/result.final.md", BR=EV + "root/brief-root.md", MSG=EV + "below/message-e-after-referees.txt",')
s = rep(s, '"quotes_e.json"', '"quotes_f.json"')
s = rep(s, 'cut("l2a_who", "L2a", "Written by one fresh instance on 3 December 2026; read by nobody.")',
        'cut("l2a_who", "L2a", "Three referees have read the text as returned, a part each, and found no gap,", "have been read by nobody.")')
s = rep(s, 'cut("l2b_given", "L2b", "**Theorem L (wide form).** *Given:*", "3 (a), (b), (c), 4.*")',
        'cut("l2b_given", "L2b", "**Theorem L (wide form).** *Given:*", "what Statements 3 and 4 are given).*")')
s = rep(s, 'cut("l2b_from", "L2b", "As in R (`r/result.final.md`, part 1) and T200 (`t200/result.as-returned.md`, part 1):")',
        'cut("l2b_from", "L2b", "As in R (`r/result.final.md`, part 1) and T200 (`t200/result.final.md`, part 1; I wrote from `t200/result.as-returned.md`):")')
s = rep(s, 'cut("l2a_claim", "L2a", "**Claim C(r)**, for a size r:", "|N| ≤ NU(r).")', 'cut("l2a_claim", "L2a", "**Claim C(r)**", "|N| ≤ NU(r).")')
mark = 'print("RESULT quotations cut:"'
add = r'''cut("t200_3o_full", "T200", "*(3°) sa, Theorem A, its second inequality, with Theorem B (b), and one line drawn here.", "the table does not need that inequality.*")
cut("t200_3s_foot", "T200", "sa's first sentence says what its numbers are given:", "\"NOT covered: any m > 200.\"*")
cut("t200_g2_full", "T200", "*(2) R, Statement 2:", "referee tb's change 5.)*")
cut("t200_g4_full", "T200", "*(4) Of the paragraph \"Given\" of T24 these numbers and no others", "without these lemma numbers.*")
cut("t200_nothing_full", "T200", "*No numbered hypothesis. Nothing else is given;", "referee tb's change 1.)*")
cut("t200_nochange_full", "T200", "**No number of the text as returned has changed, and no clause of (a), (b), (c) of either statement**", "the proof (ii) have.")
cut("t200_remV_full", "T200", "**Remark V (not a theorem): what stands under the sizes 26 to 38 now.", "nobody looked up.")
cut("t200_star", "T200", "X\\*(m), b\\*(r), os\\*(r) are the numbers of statement (I\\*)")
cut("t200_share", "T200", "\"Share\" is X·√m/2^m")
cut("t200_c_below18", "T200", "- *below 18:* b(s), NP(s), NU(s) of T24's \"Given\";", "each beside the b(s) of the \"Given\".")
cut("t200_c_NU", "T200", "NU(r) := the NU(r) of T24's \"Given\" for r = 19, 21, 23 and U(r) for r ≥ 25 (R, Statement 3).")
cut("t200_c_NP", "T200", "NP(m) := the NP(m) of T24's \"Given\" for m ≤ 24 and NP\\*(m) for m ≥ 26.")
cut("t200_bad", "T200", "it is *bad at d* (d | n) if", "bad at some d | n.")
cut("r_F4", "R", "*Given: nothing but the definitions.*", "has sum 0", after="**Remark F4 (four elements).")
cut("r_two", "R", "a bad signing of two elements has opposite signs (proved in part 3)")
cut("r_U", "R", "- so **|N(B)| ≤ U(m) :=")
cut("t26_b18", "T26", "**(b)** For r = 18, 20, 22, 24 every multiset of r elements of Z_n", "bad signings", after="**Theorem T26 (I)")
cut("r3_since", "R3", "After the referee's second look (`root/report-referee-three-2.md`, part 4) its three replacements were made, word for word:", "no referee has read the text since.")
cut("r3_cor4", "R3", "- **Corollary 4 (limits: part (c)).**", "0.9364.)")
cut("r3_Q", "R3", "the bound of Theorem Q: 3/8 for m ≥ 3, 47/128 for even m ≥ 10")
cut("br_beta", "BR", "So with β(m) := the supremum,", "of the share of bad signings")
cut("br_lower", "BR", "The rate cannot be better: m copies of one element (m even) have exactly c_m ≈ 0.80/√m bad signings (the signs add up to 0)")
cut("l1_classical", "L1", "one classical fact that is taken and not proved: a power series may be differentiated term by term inside its interval of convergence")
cut("msg_stand", "MSG", "Each was read as returned by three referees, a part each,", "has been read by nobody.")
cut("msg_ea", "MSG", "\"In my part the joining stands and I could not break it:", "word for word at its source.\"")
cut("msg_eb", "MSG", "\"The joining stands in my part.", "by my own program.\"")
cut("l2b_who", "L2b", "Three referees, fresh instances, have read the text as returned, a part each, and found no gap,", "have been read by nobody.")
cut("l2b_starword", "L2b", "let **b\\*(r)** be the largest number of bad signings of a multiset of r elements")
cut("l2a_Nid", "L2a", "(N's N′(B) is R's: part 3.2.)")
cut("br_U", "BR", "**Corollary U** (refereed; in Lean in my copy).", "bad on Z_(n′).")
cut("br_Q", "BR", "**Theorem Q** (last night; three computer-assisted proofs,", "not in Lean")
cut("r3_Qtaken", "R3", "\"Theorem Q was taken as the brief states it.\"")
cut("sa_U", "SA", "|N′(B)| ≤ 2^m·U°(m)", "|N′(B)| ≤ 2^m·U°(m)", after="**Theorem A (the sum).**")
'''
s = rep(s, mark, add + mark)
tail = r'''
# ---- added for the revision: Theorem L as returned against final, the single numbers, the hashes
def clause(t, pats):
    return [bool(re.search(p, t)) for p in pats]
PA = [r"\*\*\(a\) If r is even: B has at most \(1/4\)·C\(r, r/2\) bad signings outside F_0\(B\); so at most \(5/4\)·C\(r, r/2\) bad signings\.\*\*",
      r"\*\*\(b\) If r is odd: B has at most \(3/4\)·M\(r\) bad signings, and at most \(11/20\)·M\(r\) bad signings with a sum other than ±3\.\*\*",
      r"\*\*\(c\) So β\(m\) ≤ \(5/4\)·c_m < \(5/4\)·√\(2/π\)/√m < 0\.997356/√m < 1/√m for every even m > 200\.\*\*"]
PB = [r"\*\*\(a\) if r is even, B has at most \(1/4\)·Z\(r\) bad signings outside F_0\(B\)\*\* \(so at most \(5/4\)·Z\(r\) bad signings\);",
      r"\*\*\(b\) if r is odd, B has at most \(3/4\)·M\(r\) bad signings, and at most \(11/20\)·M\(r\) bad signings with a sum other than ±3\.\*\*",
      r"\*\*\(c\) So β\(m\) ≤ \(5/4\)·c_m < \(5/4\)·√\(2/π\)/√m < 0\.99736/√m < 1/√m for every even m > 200\.\*\* \(And β\(r\) ≤ \(3/4\)·c_r for odd r > 200, which is not asked\.\)"]
Q["abc_a"] = str(clause(T["L2a"], PA) == clause(T["L2ar"], PA) == [True] * 3)
Q["abc_b"] = str(clause(T["L2b"], PB) == clause(T["L2br"], PB) == [True] * 3)
print("RESULT clauses (a), (b), (c) stand word for word in the copy as returned and in the final text: text a", Q["abc_a"], "; text b", Q["abc_b"])
import hashlib
def sha(k):
    with open(P[k], "rb") as f: return hashlib.sha256(f.read()).hexdigest()
Q["sha_a"], Q["sha_b"] = sha("L2a"), sha("L2b")
Q["sha_msg_ok"] = str(Q["sha_a"] in T["MSG"] and Q["sha_b"] in T["MSG"])
print("RESULT sha256 of the two final texts stand in the coordinator's message:", Q["sha_msg_ok"])
with open(EV + "below/t200/inputs200.out", "rb") as f: hin = hashlib.sha256(f.read()).hexdigest()
Q["sha_inp"] = hin
Q["sha_inp_places"] = f"text a {T['L2a'].count(hin)}, text b {T['L2b'].count(hin)}"
vals = {10: 292, 11: 344, 12: 1078, 13: 1260, 14: 4046, 15: 4654, 16: 15218, 17: 17394}
def whole(k, v): return len(re.findall(r"(?<![0-9])" + str(v) + r"(?![0-9])", T[k]))
Q["single_T200"] = ", ".join(f"b({r}) = {v}: {whole('T200', v)}" for r, v in vals.items())
Q["single_R"] = ", ".join(f"b({r}) = {v}: {whole('R', v)}" for r, v in vals.items())
print("RESULT places of b(10..17) as whole numbers: T200:", Q["single_T200"], "| R:", Q["single_R"])
lst = "0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394"
Q["list17"] = ", ".join(f"{k}: {T[k].count(lst)}" for k in names)
print("RESULT places of the list of seventeen:", Q["list17"])
for nm, ph in [("s_Rexact", "the exact 8, 28, 96, 344, 1260, 4654, 17394"), ("s_8x", "8·4046"), ("s_8y", "8·15218"), ("s_le", "3538 ≤ 4654 and 13072 ≤ 17394"),
               ("s_Nid_a", "N's N′(B) is R's"), ("s_iip", "(ii′)"), ("s_22", "22, 28, 78"), ("s_cmle", "c_m ≤ β"), ("s_54", "β(m) ≤ (5/4)·c_m"), ("s_45", "(4/5)·c_")]:
    Q[nm] = ", ".join(f"{k}: {T[k].count(ph)}" for k in names)
    print(f"RESULT places of '{ph}':", Q[nm])
Q["s_U1"] = f"text a {T['L2a'].count('0.249169')}, text b {T['L2b'].count('1.249170')}"
Q["s_exactcm_br"] = str(T["BR"].count("exactly c_m"))
Q["ncuts"] = str(sum(1 for k, v in Q.items() if isinstance(v, str) and len(v) > 25 and not k.startswith(("chk_", "same_", "search_", "s_", "single_", "list17", "facts_", "sha_"))))
with open("quotes_f.json", "w", encoding="utf-8") as f:
    json.dump(Q, f, indent=1, ensure_ascii=False, sort_keys=True)
print("RESULT quote_f.py done")
'''
s = s + tail
open("quote_f.py", "w", encoding="utf-8").write(s)

a = open("arith_e.py", encoding="utf-8").read()
a = rep(a, '"arith_e.json"', '"arith_f.json"')
old = 'with open("arith_f.json", "w", encoding="utf-8") as f:'
new = r'''# ---- added for the revision
def up6(num, den):
    """smallest k with k/10^6 >= num/den"""
    k = num * 10 ** 6 // den
    while k * den < num * 10 ** 6: k += 1
    return k
allb = dict(small); allb.update({r: circ[r]["b"] for r in circ})
allbs = dict(small); allbs.update({r: star[r]["b"] for r in star})
C6 = 997356; O6 = 598414
f1 = [m for m in range(1, 201) if not allb[m] ** 2 * m * 10 ** 12 < C6 ** 2 * 4 ** m]
f1o = [m for m in range(1, 201, 2) if not allb[m] ** 2 * m * 10 ** 12 < O6 ** 2 * 4 ** m]
shall = {m: share_up(allb[m], m) for m in range(1, 201)}
mxall = max(shall, key=lambda m: shall[m]); mxodd = max(range(1, 201, 2), key=lambda m: shall[m])
u1 = [m for m in range(2, 201, 2) if not 4 * (allb[m] - comb(m, m // 2)) <= comb(m, m // 2)]
u1s = [m for m in range(2, 201, 2) if not 4 * (allbs[m] - comb(m, m // 2)) <= comb(m, m // 2)]
ex = {m: up6(allb[m] - comb(m, m // 2), comb(m, m // 2)) for m in range(2, 201, 2)}
exs = {m: up6(allbs[m] - comb(m, m // 2), comb(m, m // 2)) for m in range(2, 201, 2)}
mex = max(ex, key=lambda m: ex[m]); mexs = max(exs, key=lambda m: exs[m])
low = [m for m in range(2, 201, 2) if not comb(m, m // 2) <= allb[m]]
u2 = [r for r in range(1, 201, 2) if not 5 * allb[r] <= 4 * comb(r, r // 2)]
u2eq = [r for r in range(1, 201, 2) if 5 * allb[r] == 4 * comb(r, r // 2)]
t24v = {r: b24[r - 1] for r in range(18, 24)}; tabv = {r: circ[r]["b"] for r in range(18, 24)}
cl = {m: circ[m]["closes"] for m in (18, 20, 22, 24)}
tq = {m: 9 * m < 64 for m in (4, 6, 8)}
c5 = F(25, 16) * 2 / pi_lo; c3 = F(9, 16) * 2 / pi_lo
pu = one(r"π enters as 3\.\d+ < π < (3\.\d+)", l1, "pi up"); pi_hi = F(pu)
out["rev"] = dict(c_fail=f1, c_fail_odd=f1o, largest_all=fmt(shall[mxall]), at_all=mxall, largest_odd=fmt(shall[mxodd]), at_odd=mxodd,
    u1_fail=u1, u1_fail_star=u1s, excess=fmt(ex[mex], 6), excess_at=mex, excess_star=fmt(exs[mexs], 6), excess_star_at=mexs, lower_fail=low,
    u2_fail=u2, u2_equal=u2eq, t24_18_23=list(t24v.values()), table_18_23=list(tabv.values()),
    table_ge_t24=all(tabv[r] >= t24v[r] for r in t24v), closes_18_24=list(cl.values()), tq_4=tq[4], tq_6=tq[6], tq_8=tq[8],
    b2_is_2=small[2] == 2, b4_is_Z4=small[4] == comb(4, 2),
    c997356=c5 < F(997356, 10 ** 6) ** 2, c997355=F(25, 16) * 2 / pi_hi < F(997355, 10 ** 6) ** 2,
    c598414=c3 < F(598414, 10 ** 6) ** 2, c598413=F(9, 16) * 2 / pi_hi < F(598413, 10 ** 6) ** 2, pi_hi=pu,
    sha_inp=sha(INP), sha_t24=sha(T24))
for k, v in out["rev"].items():
    print("RESULT rev", k, ":", v)
with open("arith_f.json", "w", encoding="utf-8") as f:'''
a = rep(a, old, new)
a = rep(a, 'print("RESULT arith_e.py done")', 'print("RESULT arith_f.py done")')
open("arith_f.py", "w", encoding="utf-8").write(a)
print("RESULT mk_f done")

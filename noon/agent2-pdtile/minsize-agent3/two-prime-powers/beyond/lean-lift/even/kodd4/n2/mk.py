# builds result.md from body.txt: a few replacements, the looked-up end time, and the output lines copied verbatim
import subprocess, re
t = open("body.txt").read()
def rep(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:60])
    t = t.replace(a, b)
end = subprocess.run(["date", "-u", "+%H:%M"], capture_output=True, text=True).stdout.strip()
rep("One instance, about seventy minutes.", f"One instance, between 18:19 and {end} UTC (machine clock).")
rep("`nlib.out`: the two agree on 600 random systems (300 of them with set sizes 1 to 3 instead of p − 1), and reproduce",
    "`nlib.out`: the two agree on every random system of the self-check (300 draws with the true sizes on {3, 5}, {3, 7}, {5, 7}, {3, 5, 7}, those with more than 12 elements skipped; 300 draws with set sizes 1 to 3 instead of p − 1 on sets of three to five primes; each with and without the compatibility rule), and reproduce")
rep("and fails for cliques 2, 2, 2 (14 sets against #S ≥ 12 from the general bound).",
    "and fails for cliques 2, 2, 2 (14 odd edgeless sets against k ≥ 6 from the general bound #S ≥ 2n).")
rep("- Lemma 3: `test3.py` (random systems on eleven sets of up to six primes; two elements with disjoint types are merged; the merges that keep the graph against those that do not): line `test3_31.out`. Its special case \"one private element from each prime of a set J of pairwise sharing primes\": `tests2.py` [C].",
    "- Lemma 3: `test3.py` (random systems on eleven sets of three to six primes, five of them without 3; two elements with disjoint types are merged): **76,055 merges that create no new edge (24,177 with more than two primes in the two types together): N raised in none**, equal in 70,002 (equality is the rule: a strict drop needs a coincidence), lower in the others; of 13,649 merges that create a new edge, 161 raised N (the phenomenon of U7; two are printed in `test3_31.out`). Its special case \"one private element from each prime of a set J of pairwise sharing primes\": `tests2.py` [C], 10,426 merges (2,166 with #J ≥ 3), N raised in none.")
rep("- Theorem 4: `tests2.py` [T4] (one or two groups of 2 to 4 primes, multiplicities up to the largest possible, on seventeen sets of 3 to 7 primes, among them sets without 3 and sets that are not initial segments); the law in step (ii): [L1].",
    "- Theorem 4: `tests2.py` [T4] (one or two groups of 2 to 4 primes, multiplicities up to the largest possible, on seventeen sets of 3 to 7 primes, eight of them without 3, most not initial segments): **23,724 systems (8,433 with two groups; 9,601 with a multiplicity above 1): none above the family**, none equal. The law in step (ii): [L1], 12,130 systems with one to three groups, the formula exact in all.")
rep("- Theorem 5: `tests2.py` [T5] (stars with up to six leaves, multiplicities up to 3); the pointwise claim D_s ≤ k(F_1 ∪ q) − k(F_1): `test4.py`, every (q, L_1, R_1) with at most five primes ≤ 31 and with at most seven primes ≤ 23.",
    "- Theorem 5: `tests2.py` [T5] (stars at a random prime, multiplicities up to 3): **12,273 systems (4,964 with three or more leaves; 5,050 with a multiplicity above 1): none above the family**, none equal. The pointwise claim D_s ≤ k(F_1 ∪ q) − k(F_1): `test4.py`, every (q, L_1, R_1) with at most five primes ≤ 31 (28,510 cases, 2,650 equalities) and with at most seven primes ≤ 23 (16,472 cases, 1,072 equalities): no failure.")
rep("- Proposition 6 beyond two groups: [P6] (three groups; needs six primes, so few cases).",
    "- Proposition 6 beyond two groups: [P6], 526 systems with three groups and multiplicities: N ≤ the formula in all (equal in 272), none above the family.")
rep("`pfr.py`: random forests with all components even on 8, 10 or 12 primes (the first ones, or a random subset of the primes ≤ 47): line `pfr_41.out`.",
    "`pfr.py`: random forests with all components even on 8, 10 or 12 primes (the first ones, or a random subset of the primes ≤ 47): 146,911 forests (58,955, 58,405, 29,551), no failure of (PF); the smallest relative slack, 0.048, is at a star on twelve primes (a proved case).")
rep("- Conjecture N itself, where graph estimates are weakest (`search.py`: heavy sharing, elements in three or more primes, edges at 3, primes 17, 19, 23, 29, 31 together): line `search_51.out`; and `free.py`: no system above the family, also none among the generalised systems with set sizes 1 to 4 (there (PF) is the case \"all sizes 1\").",
    "- Conjecture N itself, where graph estimates are weakest (`search.py`: heavy sharing, edges at 3, primes 17 to 31 together): 24,591 systems with a shared element on four to seven primes (11,232 with an element in three or more primes; 18,007 with an edge at 3): **none above the family**, none equal; the nearest is printed in `search_51.out` (N − K_fam about −6.94·10^(−18) on {3, 17, 19, 23, 29, 31}; the exact fraction is in the line). `free.py`: 4,617 more systems with the true sizes and 4,702 \"generalised\" systems with set sizes 1 to 4 instead of p − 1: none above the family with the same sizes (for all sizes 1 and a cluster graph that statement is (PF)).")

m5 = re.search(r"systems (\d+) \(two groups: (\d+); with a shared element whose type is a proper subset of its group: (\d+)\); N > K_fam: (\d+); equal: (\d+)", open("test5_61.out").read())
assert m5 and m5.group(4) == "0"
g5 = [format(int(x), ",") for x in m5.groups()]
rep("The law in step (ii): [L1], 12,130 systems",
    f"The full statement, with further shared elements whose types are arbitrary subsets of a group: `test5.py`, {g5[0]} systems on ten sets of four to seven primes ({g5[1]} with two groups; {g5[2]} with a shared element whose type is a proper subset of its group): none above the family, {g5[4]} equal. The law in step (ii): [L1], 12,130 systems")
rep("All statements were tested with programs of my own from the definition (§3): no failure.",
    "Every statement claimed below was tested with programs of my own from the definition (§3): no failure (an earlier form of Proposition 6, for all tree-like systems, failed its test and is withdrawn: Statement 9 (b)).")
rep("`test4.py`, `test4_31_5.out`, `test4_23_7.out`;", "`test4.py`, `test4_31_5.out`, `test4_23_7.out`; `test5.py`, `test5_61.out`;")
rep("Tested only up to six primes.", "Tested only up to six primes (`test3.py`), and through Theorems 4 and 5 up to seven.")

rep("(Role U's Observation U7 shows that merges can raise N; by Lemma 3 such a merge creates a new edge.)",
    "(Role U's Observation U7 shows that merges can raise N; by Lemma 3 such a merge creates a new edge.) **Corollary 3′ (lean systems are enough).** Call a system *lean* if there is no shared element y and prime p ∈ τ(y) such that p shares with every other prime of τ(y) an element other than y. Every system 𝒮 has a lean system 𝒮° on the same 𝒱 with the same sharing graph and N(𝒮) ≤ N(𝒮°); so Conjecture N need only be proved for lean systems (in a lean system two primes that share an element of type {p, q} share nothing else).")
rep("**Theorem 4 and Proposition 6.** *(i) Reduction.*",
    "**Corollary 3′.** If y, p are as in the definition, replace y in A_p by a new private element y_p: the old system is the merge of y (type τ(y) ∖ {p}) and y_p (type {p}) in the new one, where p is incompatible with every prime of τ(y) ∖ {p}; by Lemma 3 N does not decrease, and the graph is the same. Each step lowers Σ_x (#τ(x) − 1) by one, so the process ends, at a lean system. If p, q share y of type {p, q} and another element z, then y, p violate leanness. ∎\n\n**Theorem 4 and Proposition 6.** *(i) Reduction.*")
rep("Its Proposition 5 itself and its recursion U are not used.",
    "Its Proposition 5 itself and its recursion U are not used. (S's Proposition 5 has a bound for a star, N(𝒮) ≤ K_fam(𝒱 ∖ q) + K_fam(𝒱 ∖ nb(q)) − K_fam(𝒱 ∖ nb(q) ∖ q); that is at most K_fam(𝒱) exactly when the family's gain of q does not decrease from 𝒱 ∖ nb(q) ∖ q to 𝒱 ∖ q, for which S says it has no proof (its §7). Theorem 5 goes another way and gives K_fam(𝒱) itself.)")
rep("U7 (statement only) is the reason for the form of Lemma 3.",
    "U7 (statement only) is the reason for the form of Lemma 3. By its own summary (the line \"Not proved (1)\" in the search output) U has the case of one edge alone only by computation, for the primes up to 31.")
rep("Lemma 3, Theorems 4 and 5,", "Lemma 3 with Corollary 3′, Theorems 4 and 5,")

rep("(written in minutes; its counts by hand only for two and four primes).", "(written in minutes; its counts were checked by hand only on one graph with two primes and one with four).")
rep("false, Statement 9 (b); it would have given stars and paths at once.", "false, Statement 9 (b); it would have reduced every tree-like system to (PF).")
rep("## Appendix: the output lines (copied by `mk.py`)", "## Appendix: the output lines (copied by `mk.py`)\n\n(In these lines \"Lemma 1\" and \"formula\" mean the product formula of Proposition 6, N = Σ_F P_𝒱(F)·n̄(F, G[F]); \"cluster systems\" are those of Proposition 6; the lines of `free.py` that print single examples are left out, and long lines are cut.)")

rep("I searched the other texts for none of these beyond the places named in §4.", "Beyond the places named in §4 I searched S's and U's texts only for the phrases \"never raises\", \"no new edge\", \"same graph\", \"parity class\", \"injection\", \"reverse the sign\", \"flip the sign\": no line found. That is a search for words, not a reading of U's proofs.")
out = [t.rstrip(), ""]
files = ["nlib.out", "pf_2_43.out", "pf_3_43.out", "pf_4_43.out", "pf_5_43.out", "pf_6_43.out", "pfr_41.out", "tests2_101.out", "tests2_102.out",
         "test3_31.out", "test4_31_5.out", "test4_23_7.out", "test5_61.out", "free_true_1.out", "free_gen_2.out", "chk.out", "search_51.out"]
for f in files:
    out.append(f"`{f}`:")
    out.append("")
    out.append("```")
    for line in open(f).read().rstrip().split("\n"):
        if line.startswith(("FREE-FAIL", "C-FAIL")):
            continue          # the examples of free.py are long; two of them are in chk.out
        out.append(line if len(line) <= 330 else line[:330] + " … (cut; whole line in the file)")
    out.append("```")
    out.append("")
open("result.md", "w").write("\n".join(out) + "\n")
print("written", len("\n".join(out).split()), "words; end time", end)

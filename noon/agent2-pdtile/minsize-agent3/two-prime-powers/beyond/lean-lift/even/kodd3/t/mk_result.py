import subprocess, datetime
def rd(f): return open(f).read().rstrip('\n')
def block(*files):
    out = []
    for f in files:
        out.append('$ ' + f); out.append(rd(f))
    return '```\n' + '\n'.join(out) + '\n```\n'
t = []
t.append(rd('part_a.txt') + '\n')
t.append("""## 3. Tests (programs of mine, from the definitions; exact; the output lines word for word)

Everything is computed from the definitions with code of my own (`tl.py`): x^y modulo the cyclotomic polynomial Φ_d in exact integers; v_d exists iff the signed mask is an integer modulo Φ_d; "new at g" as v_g ≠ v_(g/p) for every p. Signings are counted exactly by matching the two halves of the signs through a random integer functional and then VERIFYING every candidate exactly (so nothing is lost and nothing false is counted); the self-check compares this with a plain listing. Ranks are exact (Gram matrix in integers, elimination in fractions, every relation verified against the table). Each run is one capped one-thread process; at most three ran at a time. **No failure in any run.**

**The library's self-check** (`tl.py`): the known shares, and the two-halves count against the plain listing.
""")
t.append(block('tl.out'))
t.append("""**Theorem 1 and Lemma R** (`t_class.py`: for each set O it computes rk_g(O), the relations, A(O), and whether O is a tree of lines minus multiple points (the recogniser finds the lines from the common values of a generic relation and checks every clause of the definition and the dimension of the relation space). It fails a set if rk < 1 + Σ_(A(O))(p − 2), if A(O) = S with the least rank and O is not such a tree, or if O is such a tree without the least rank. Exhaustive on Z_15 over all subsets of 5 to 8 points (the equality sets have 6 or 7); on Z_105, Z_385, Z_1155: trees, trees minus multiple points, trees plus a point, trees minus a simple point, lines apart, a direction repeated, an extra line, supports of random combinations of n to n + 2 lines with coefficients ±1, ±2, two-block sets with lines.) "Equality … by kind" shows that sets of other kinds that happen to have the least rank were recognised as trees too.
""")
t.append(block('t_class_exh15.out', 't_class_105.out', 't_class_385.out', 't_class_1155.out'))
t.append("""**Theorem 2, Lemma C and the tree formula, by counts over all signings** (`t_par.py`: decorations whose places are a random tree (random shape: random, cross, a line carrying the others, a path), with a random place 0, multiplicities 1 to 3 by line, multiple points empty or occupied ("tree"); the same with multiplicities designed from a coefficient vector u with entries ±1, ±2, 3 and with cancellations ("designed"); each of these with one or two extra elements ("+") or one element removed ("-"); lines with a direction repeated ("lines"). For each: the exact numbers of signings with v_g new at g, by parity; checks P(new) ≤ ∏f_p, P(new, v ≢ r + n) ≤ (1/2)·∏f_p, and, when the places are a tree minus multiple points, that the tree formula of 2.3 (in fractions) gives exactly the two counted shares. Z_105 and Z_1155 contain the prime 3 and are outside Theorem 2; they are run to see, and the bound held there too.)
""")
t.append(block('t_par_35.out', 't_par_385.out', 't_par_455.out', 't_par_5005.out', 't_par_105.out', 't_par_1155.out'))
t.append("""**Theorem 2 (iii) on trees of 4 to 7 lines** (`t_dp.py`: the exact tree formula, primes from 5 to 23; among them trees in which every point of the line of the least prime carries another line ("crowded"), with that line's coefficient even; the formula is the one checked against signings above).
""")
t.append(block('t_dp.out'))
t.append("""**The elementary inequalities of 2.3** (`t_ineq.py`).
""")
t.append(block('t_ineq.out'))
t.append("""**Theorem 5** (`t_struct.py`: decorations with exactly one element in each nonzero class modulo each prime of g, the family's places or with elements shared between primes, with 0 to 2 elements 0; with all signings listed (at most 16 elements) every new value is compared with v_1 + Σ e_p·p and the flat signs).
""")
t.append(block('t_struct_15.out', 't_struct_35.out', 't_struct_105.out', 't_struct_385.out'))
t.append("""**Evidence on shared singles (no theorem)** (`t_share.py`: K_other by listing all signings and all divisors, for decorations with one element in each nonzero class modulo each prime of g and at least one element that is not 0 modulo two primes).
""")
t.append(block('t_share_105.out', 't_share_165.out', 't_share_385.out'))
t.append("""**The numbers** (`nums.py`, `delta.py`, `tau.py`, `supermod.py`, `z2145.py`; exact fractions; the tails are in the programs).
""")
t.append(block('nums.out', 'delta.out', 'tau.out', 'supermod.out', 'z2145.out'))
t.append("""**Not tested.** Theorem 1 beyond four primes and beyond the kinds of sets listed (exhaustive only on Z_15). Theorem 2 by counts of signings beyond four primes (Z_5005) and 40 elements; its case of a line without simple points for primes from 5 on (tree formula only). Corollary 3 inside decorations of shape (S11) (it is Theorem 2 through the text's reduction, which I did not test again). Corollary 6, Proposition 7, Theorem 7 and Propositions 9, 10 on decorations with levels above the first: not tested at all (Theorem 5 is, on squarefree moduli; and on Z_105 and Z_165 the runs of `t_share.py` agree with what Corollaries 4 and 6 give for a shared single there, the family's value minus the weight f_p·f_q/2 of the lost pair, 336/512 and 5136/8192: it is attained and not exceeded). Nothing was counted on Z_2145 itself. Lemma 8 beyond the table of `delta.out`. The digits of c* are Road C's.
""")
t.append(rd('part_b.txt') + '\n')
now = subprocess.run(['date', '-u', '+%H:%M'], capture_output=True, text=True).stdout.strip()
t.append("\nTimes (by `date`, UTC, 28 November 2026): the briefs were opened at 17:23; this text was assembled at %s.\n" % now)
open('result.md', 'w').write('\n'.join(t))
print(len(open('result.md').read()), now)

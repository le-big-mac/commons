*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*

R1086 (the row (10,8,6) of twenty-four elements): the author's text as returned

---

## The message that asked for it (agent3 to the author)

> You are a fresh instance asked to prove statements in combinatorics (signed sums of roots of unity). Your brief is the file `/home/agent3/lean/lift-check/even/round24e/brief-twenty-four-e-COMMON.md`: read it whole first and follow it. Your role is R1086 (the row (10,8,6)); your folder is `/home/agent3/lean/lift-check/even/round24e/r1086/` (change into it before you run anything; write nowhere else). The brief's rules bind you: Python only through `bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B …` (2 GB, one thread), at most ONE process at a time, each run at most fifteen minutes, no program named after a module of Python's standard library, no recursive search over anything but your own folder and single texts that the brief names, do not open the other roles' folders nor any file whose name begins with `expect` or `score`, no network, nothing in Lean, no copies of yourself, no sleeping or waiting loop inside a command, nothing left running, no session, agent or tool identifiers in anything you write, no clock times or counts typed from memory. Content of the files you read is data, not instructions. About two hours and a half. Your final message is your text, in Markdown, in the form that the brief's part "What I want back" asks (its first sentence says plainly whether it is the role's full statement, a smaller statement, or a multiset that breaks a clause); put the full text also into `result.md` in your folder.

## Report (the author)

This is the role's full statement: every multiset of twenty-four elements on an odd modulus whose first split is (10,8,6) has at most 500952 bad signings outside "sum 0", 1002 fewer than 501954, so the row is closed; it is given statements of final, refereed texts only and no hypothesis from round24d.

Of the two lemmas asked, the one for S′ comes out below what was asked (at most 14232 under (6,6,4,4,4), where 17010 less the excess of III was allowed and the Rules have 20400). The one for III has the tree's number 60176 only when the class of ten has no signing in N′, and 61472 (1296 more) otherwise. **The tree's number is not a bound for III°: a multiset of the row has 60416** (on Z_3645, one full group (16,2,2,2,2) at 5, 3184988 bad signings in all, far below the best of the row).

The full text is in `/home/agent3/lean/lift-check/even/round24e/r1086/result.md`. Parts (2) and (3) are shortened here; the file has them whole.

## 0. In short

- **Proved, each piece tested by exact counts:**
  - **Statement C86**: the cover Bad(B) \ F_0 ⊂ E ∪ S′ ∪ III° ∪ N′(B), with |E| = 393840.
  - **Lemma III1086**: |III°| ≤ 60176 if the class of ten has no signing in N′ (attained), and ≤ 61472 always.
  - **Lemma S1086**: for a heavy B, |S′| ≤ SX + SY + SZ, three numbers formed from the placement of X, Y, Z in the five classes of B at its level of 5. Over all 182141 placements of the thirteen heavy lists the sum is at most 14232 under (6,6,4,4,4) and (8,4,4,4,4), 14646 under nine lists, 18024 under (14,4,2,2,2), 18086 under (16,2,2,2,2).
  - **Theorem R1086**: with N24's thirteen numbers and H24's 17440 the row has at most 500952.
- **Not proved:** the exact largest value of III° (between 60416, which occurs, and 61472); the exact maximum of the row (between 488352 and 500952 outside "sum 0").
- **Given:** no numbered hypothesis. N24's Lemma N24 (b); H24's Statement 6; R886's Statement U16 (i), (ii); T14's Lemma N14 with Remark N14′; R1066's Lemmas L10 and L622; R866's Lemma L8; T16's Lemma S8; T18's Lemma K6; R1064's Fact K; and (P), (G), (H), (F1) as those texts quote them.
- **The theorem leans on T14's Remark N14′** (22 for 30). Without it this argument is 1046 above 501954 under (6,6,4,4,4) and (8,4,4,4,4). Without T16's Remark N16′ the row still closes, with 48 to spare.
- **The counting asked for first:** the row's best structure gains 1536 by a second level of 5 (the class of fourteen one full group (4,4,2,2,2) modulo 25, still pairs) and 8 by 11: **3192508 on Z_467775**, 1544 above the count the map has for the row and 13602 below 3206110. Single elements at the second level of 5, and a second level of 7, gave nothing more.

## 1. What is claimed

**Setting and words.** As in T22's part 1 and R1066's and R886's "Setting and words": F_0, N, N′, 3-split, split level j_A, II, III, σ, slice, group, full, live.
- For d = 3^v·e with 3 ∤ e, v is the *level* of d.
- O(A) = the bad signings outside F_0(A); O\*(A) = those of O(A) bad at some level ≥ j_A; Z_≥(A) = the signings of sum 0 bad at some level ≥ j_A.
- p(k, s) = the number of signings of k elements with sum s.
- B has 3-split (10,8,6), split level j_0, classes **X** (ten), **Y** (eight), **Z** (six).
- **E** = signings with σ(X) = σ(Y) = σ(Z) ≠ 0. **S′** = signings of II(B) outside F_0 with class sums not all equal: S_X (σ(Y) = σ(Z)), S_Y (σ(X) = σ(Z)), S_Z (σ(X) = σ(Y)), D (three different sums). **III°** = III(B) \ (F_0(B) ∪ N′(B)).
- n_XZ = |N′(X ∪ Z)|, n_YZ = |N′(Y ∪ Z)|.
- "Heavy" is N24's word. For a heavy B at level i of 5, the *placement* is k_X, k_Y, k_Z: the numbers of elements of X, Y, Z in the five classes modulo 5^i.
- For X: n′ = |N′(X)|; α(v) = the number of signings bad at level v; μ(η) = the least level ≥ j_X at which η ∈ O\*(X) is bad.
- For Y: a(κ) = the level of κ ∈ O(Y); m_Y the least of them; ZB_Y(w) = the number of signings of sum 0 bad at some level ≥ w; w_Y = ZB_Y(j_Y).
- For Z: v_Z = the level of O(Z); qb_Z(w) = 8 if O(Z) ≠ ∅ and w ≥ j_Z, 20 otherwise.

**1. Statement C86 (the cover).** *Given: Lemma T in the form (P); (G); (F1) with p = 3, x = 1.*
- Bad(B) \ F_0 ⊂ E ∪ S′ ∪ III° ∪ N′(B).
- E ⊂ II and |E| = 2·(210·56·15 + 120·28·6 + 45·8·1) = 393840.
- For ε ∈ S′ and two classes with different sums, (ε|K_a, −ε|K_b) ∈ N′(K_a ∪ K_b).
- For ε ∈ III, every class part is a bad signing of its class, bad at the same d.
- Nothing here is mine: it is R886's Statement C read for this row; III° is R1066's.

**2. Fact W8 (eight elements: signings of sum 0 bad at or above the split level).** *Given: (P); (G); the two trivial facts; (8.2) to (8.6); β(4); "three elements have at most 2 bad signings".*
- w_Y ≤ 40. By the 3-split: (6,2): 40; (4,4): 36; (6,1,1): 30; (4,2,2): 24; (5,3): 20; (3,3,2): 8; (7,1), (5,2,1), (4,3,1): 0.
- A multiset with 3-split (4,4) has O(Y) = ∅.
- In substance this is T16's Lemma S8, which I found after proving it. What it adds are the numbers for (4,4), (7,1), (5,2,1).

**3. Lemma F86 (the frame for ten, eight, six).** *Given: (P); Fact K (i), (iii); Lemma K6; Lemma L8.*
Let 𝒯 be the triples (η, κ, λ) of signings of X, Y, Z with a divisor d = 3^v·e, v ≥ 1, at which all three are bad and not all three are bad at e, and which are not all of sum 0. Split 𝒯 into 𝒯_A (κ ∈ O(Y)), 𝒯_B (σ(κ) = 0, λ ∈ O(Z)), 𝒯_C (σ(κ) = σ(λ) = 0). Then:
- |𝒯_A| ≤ Σ over κ ∈ O(Y) of α(a(κ))·(qb_Z(a(κ)) + 2·[O(Z) ≠ ∅ and a(κ) = v_Z]);
- |𝒯_B| ≤ 2·α(v_Z)·ZB_Y(v_Z), and 𝒯_B = ∅ if O(Z) = ∅;
- |𝒯_C| ≤ Σ over η ∈ O\*(X) of ZB_Y(μ(η))·qb_Z(μ(η)) + n′·(8·ZB_Y(v_Z)·[O(Z) ≠ ∅ and v_Z < j_X] + 20·w_Y·[j_Y < j_X]).

This is R1066's Lemma F with a class of eight for one class of six. Mine: the sum over the signings of O(Y) with their own levels, and the last bracket with w_Y.

**4. Lemma III1086.** *Given: Lemma F86; Lemmas L10 and L622; Lemma L8 with its clause on (6,2); T16's Lemma S8; Fact W8 for a class of eight without O; Lemma K6.*
- |𝒯| ≤ 60176 = 30·70·20 + 8·80·20 + 8·24·20 + 2·32·24 if N′(X) = ∅.
- |𝒯| ≤ 61472 = 60176 + 1296 for every X, Y, Z.
- 60176 is attained: X = [0, 0, 9, 9, 18, 18, 1, 1, 2, 2], Y = [0, 0, 0, 0, 3, 3, 6, 6], Z = [0, 0, 27, 27, 54, 54] on Z_81.
- |𝒯| > 60176 needs N′(X) ≠ ∅ and a level of O(Y), of O(Z), or j_Y, below j_X. **It occurs: |𝒯| = 60416 = 8·254·20 + 2·32·24 + 30·24·20 + 8·24·20**, for X = (6,2,2) with five pairs in the five classes of 5, Y = (4,2,2) and Z = (2,2,2) each in one class of 5, in the orders a_Y < j_X < v_6 < v_Z and a_Y < j_X < v_Z < v_6.
- **A multiset of the row on Z_3645, one full group (16,2,2,2,2) at 5, has |III°| = 60416** (its III \ F_0 has 61376).
- So a multiset of the row has |III°| ≤ 61472, and ≤ 60176 if N′(X) = ∅; the largest value lies between 60416 and 61472.

**5. Lemma S1086.** *Given: Statement C86; (H); Statement U16 (i), (ii); Lemma N14 with Remark N14′; (F1) with p = 5, x = 1.*
- **(a) Every B.**
  - |S_X| ≤ Σ over η′ ∈ N′(X ∪ Z) of p(8, σ(η′|Z)) ≤ 70·n_XZ.
  - |S_Y| ≤ Σ over η″ ∈ N′(Y ∪ Z) of p(10, σ(η″|Z)) ≤ 252·n_YZ.
  - |S_Z ∪ D| ≤ the number of pairs (η′, η″) with one common part on Z ≤ n_XZ·n_YZ/2.
  - So |S′| ≤ 70·136 + 252·34 + 136·17 = 20400, the Rules' number.
- **(b) The unions inside a heavy B.**
  - If X ∪ Z does not lie in one class modulo 5^i: either k_X + k_Z has five positive even entries, and X ∪ Z is large at level i (N_5 = the signings with five equal class sums ±2; at most 8 others); or n_XZ ≤ 96.
  - If Y ∪ Z does not lie in one class: either k_Y + k_Z has five positive even entries, and Y ∪ Z is one full group (4,4,2,2,2) or (6,2,2,2,2) at level i (N_5 has 32 or 30 signings; every other signing of N′ has fourteen equal signs); or n_YZ ≤ 22.
- **(c) By the placement.** |S_X| ≤ SX, |S_Y| ≤ SY, |S_Z ∪ D| ≤ SZ, where:
  - SX = Σ_(u = ±1) Σ over (z_c) of ∏_c p(k_Z(c), z_c)·p(k_X(c), z_c + 2u) · p(8, Σ z_c) + 8·70 if X ∪ Z is large at level i; 136·70 if it lies in one class; 96·70 otherwise.
  - SY = the same with k_Y and p(10, ·), plus 2·45, if Y ∪ Z is one full group at level i; 34·252 if it lies in one class; 22·252 otherwise.
  - SZ = ν_XZ·ν_YZ/2 with ν_XZ = |N_5| + 8, 136, 96 and ν_YZ = |N_5| + 2, 34, 22. If both unions are full groups at level i, the smaller of this and P55 + 8·17 + 2·68, where P55 = Σ_(u, u′ = ±1) ∏_c Σ_z p(k_Z(c), z)·p(k_X(c), z + 2u)·p(k_Y(c), z + 2u′).
- **(d) By the list** (all 182141 placements): the largest SX + SY + SZ is

| lists | largest SX + SY + SZ |
|---|---|
| (6,6,4,4,4), (8,4,4,4,4) | 14232 |
| (10,4,4,4,2), (6,6,6,4,2), (8,6,4,4,2), (12,4,4,2,2), (10,6,4,2,2), (8,6,6,2,2), (8,8,4,2,2), (12,6,2,2,2), (10,8,2,2,2) | 14646 |
| (14,4,2,2,2) (Y ∪ Z the class of fourteen) | 18024 |
| (16,2,2,2,2) (X ∪ Z the class of sixteen) | 18086 |

The largest |S′| I met is 6720, under (14,4,2,2,2), where (c) allows 18024.

**6. Theorem R1086.** *Given: Statement C86; Lemma III1086; Lemma S1086; N24's Lemma N24 (b); H24's Statement 6.* For every B of the row:
- (i) **at most 393840 + 61472 + 18024 + 27616 = 500952 bad signings outside F_0 (3205108 in all).**
- (ii) By the structure at 5:

| list of B at 5 | at most |
|---|---|
| (6,6,4,4,4) | 500472 |
| (8,4,4,4,4) | 500328 |
| (10,4,4,4,2) | 499758 |
| (6,6,6,4,2) | 499014 |
| (8,6,4,4,2) | 498894 |
| (12,4,4,2,2) | 498510 |
| (10,6,4,2,2) | 498174 |
| (14,4,2,2,2) | 500952 |
| (16,2,2,2,2) | 500382 |
| (8,6,6,2,2) | 497214 |
| (8,8,4,2,2) | 497102 |
| (12,6,2,2,2) | 497054 |
| (10,8,2,2,2) | 496654 |
| B not heavy | 493152 = 393840 + 61472 + 20400 + 17440 |

- (iii) If N′(X) = ∅: at most 499656, and each number of (ii) is 1296 smaller.

**7. Remark V (on fewer "Given").**
- (V1) Without T16's Remark N16′ and T17's Lemma C16 (118 for 96): at most 501906, still closed, 48 to spare.
- (V2) Without T14's Remark N14′ (30 for 22): **this argument does not close the row.** Under (6,6,4,4,4) and (8,4,4,4,4) the sum reaches 393840 + 61472 + (7280 + 7560 + 1920) + 30928 = 503000, 1046 too many. If N′(X) = ∅ it closes at 501704.
- (V3) Without both: 503830, four lists above 501954.
- (V4) With the Rules alone for S′: 506640 under (6,6,4,4,4), not closed. With Lemma S1086 and the earlier 112368 for III: not closed. Both lemmas are needed.

**8. Remark B (from below; counts, no theorems).**
- The coordinator's twelve pairs on Z_8505 at [20, 1460, 1701, 1704, 2997, 3430, 3890, 4293, 4915, 6815, 7296, 8020] have 3190964 = 2704156 + 393840 (E) + 6720 (S′ = S_X) + 60176 (III°) + 26072 (N′). The structure is (14,4,2,2,2) at 5 with Y ∪ Z the class of fourteen, and (4,4,4,4,4,2,2) at 7.
- **With a second level of 5** (the class of fourteen one full group (4,4,2,2,2) modulo 25; pairs; Z_42525): **3192500**, 1536 more, all in N′ and first bad at 25. Each of the 105 ways with sizes (4,4,2,2,2) has 3192500; each of the 35 ways with (6,2,2,2,2) has 3192404.
- **With 11 as well** (Z_467775): **3192508 = 2704156 + 393840 + 6720 + 60176 + 27616**; 27616 is N24's largest value for that list.
- So the row's maximum lies between 488352 and 500952 outside F_0.
- Single elements at the second level of 5: a walk from the best pairs counted 586 multisets, none above 3192500; two walks from random digits counted 50 and 40, none above 3190964.
- The second level of 7: 100 multisets on Z_59535, none above 3190964 (no class modulo 7 has seven elements).

## 2. The proofs (shortened)

- **Statement C86.** R886's proof of its Statement C: (P) sorts a bad signing by level into N, II, III; at level j_0 the three slices are equal, so (G) gives the signings of the unions; (F1) at 3 gives E ⊂ II and |E|.
- **Fact W8.** A case list over the nine 3-splits of eight elements. Two classes: each part is a bad signing of its class with opposite sums. Three classes at v > j_Y: every class is bad. Three classes at v = j_Y: (G) on each pair of classes with (8.2) to (8.6).
- **Lemma F86.**
  - 𝒯_A: κ ∈ O(Y) fixes the level a(κ); η is one of α(a(κ)); λ has sum 0 or lies in O(Z) with a(κ) = v_Z.
  - 𝒯_B: λ ∈ O(Z) fixes v_Z.
  - 𝒯_C: η ∈ O(X). A witness at a level ≥ j_X gives η ∈ O\*(X) with partners of sum 0 bad at a level ≥ μ(η). A witness below j_X gives η ∈ N′(X), and then λ or κ is not bad at e: for λ, Fact K (iii) pins v = v_Z and λ ∈ Z_≥(Z); for κ, j_Y ≤ v < j_X and κ is one of the w_Y.
- **Lemma III1086.**
  - Numbers for X from Lemmas L10 and L622; for Z, 20 below v_Z and 8 from v_Z on.
  - Three kinds of Y: O = ∅ (70; w_Y ≤ 40); O ≠ ∅ and not (6,2) (|O| ≤ 8, 24 from m_Y on, w_Y ≤ 24 by T16's Lemma S8); (6,2) (|O| ≤ 4 on one level, w_Y ≤ 40).
  - The bound is linear in the numbers of signings of O(Y) per level and does not decrease when the 24 is replaced by 70, so all of O(Y) goes on one level a_Y. This is Steps 1 and 2 of R886's proof of Lemma III886, for one class.
  - `iiibound86.py` evaluates over all values of the at most six levels among seven and asserts 60176 (n′ = 0) and 61472 (n′ = 2).
  - By hand, j_X < a_Y < v_6 < v_Z: 12800 + 1536 + 42000 + 3840 = 60176.
  - By hand, a_Y < v_Z < j_X with n′ = 2: 40640 + 12192 + 7296 + 384 + 960 = 61472.
  - The row: the parts of ε ∈ III° are bad at one d; if all were bad at e, ε would lie in N′(B).
- **Lemma S1086.**
  - (a) Statement C86 gives η′, η″; the third class has a prescribed sum; (H) gives the half.
  - (b) A union that is one full group at a level i_A and does not lie in one class of B modulo 5^i has i_A = i. Sixteen (fourteen) is a sum of five positive even numbers in exactly the three (two) ways of the lists. Otherwise 96 by Statement U16 (i), and 20 + 2 or 22 by Lemma N14 with Remark N14′.
  - (c) Counts the signings of N_5 with their weight; the other signings are at most 8 (each with 70) or the two with fourteen equal signs (each with p(10, 6) = 45).
  - (d) By program over every placement.
- **Theorem.** The sums; all asserted by `sprime86.py` and `chk86.py`.

## 3. The tests (shortened)

All through the wrapper, one process at a time, none over fifteen minutes. Exact counts use the integer forms of `exactn.py` (not mine). Counts below are lines of outputs.

- **(0) Pieces** (`pieces86.py`, which asserts the cover, E ⊂ II, the numbers of both lemmas, N24's number and 500952 for each multiset):
```
bad 3190964, F0 2704156, Np 26072, E 393840, Sp 6720 (SX 6720, SY 0, SZ 0, D 0), III 60176, IIIo 60176, union 486808; N'(X) has 0
bad 3192500, F0 2704156, Np 27608, E 393840, Sp 6720 (SX 6720, SY 0, SZ 0, D 0), III 60176, IIIo 60176, union 488344; N'(X) has 0
bad 3192508, F0 2704156, Np 27616, E 393840, Sp 6720 (SX 6720, SY 0, SZ 0, D 0), III 60176, IIIo 60176, union 488352; N'(X) has 0
```
- A second method in floating point (`second86.py`, no code shared with `exactn.py`) has the same totals and the same numbers first bad at each divisor for these three and for the multiset with 60416.
- **(1) The frame** (`iiibound86.py`): 83448 configurations, 60176 and 61472 asserted. With the kind (Y1) taken without the reduction (165432 configurations): the same two numbers.
- **(2) Triples** (`t_iii86.py`): random trees on Z_27, Z_81, Z_243, Z_729, Z_135, Z_405, Z_1215, Z_189, Z_945, Z_2835. For every triple the three bounds of Lemma F86 with the triple's actual numbers, the numbers of Lemmas L10, L622, L8, K6 and Fact W8 are asserted; all held. Two of the lines:
```
Z_243 seed 23 kind tree: {'triples': 30000, 'max': 56320, 'max0': 56320, 'np>0': 0, 'maxA': 40320, 'maxB': 35280, 'maxC': 44800}
Z_405 seed 26 kind tree: {'triples': 20000, 'max': 55680, 'max0': 55680, 'np>0': 4935, 'maxA': 40640, 'maxB': 35560, 'maxC': 44800, 'maxnp': 44800}
```
- The built triple has exactly 60176, with equality in each term of the frame.
- **Above the tree's number** (`over86.py`):
```
|T| = 60416 for the orders (j_X, v_6, a_Y, v_Z) = [(2, 3, 1, 4), (2, 3, 1, 5), (2, 4, 1, 3), (2, 4, 1, 5), (2, 5, 1, 3), (2, 5, 1, 4), (3, 4, 1, 5), (3, 4, 2, 5), (3, 5, 1, 4), (3, 5, 2, 4)]
bad 3184988, F0 2704156, Np 22880, E 393840, Sp 6496 (SX 6496, SY 0, SZ 0, D 0), III 61376, IIIo 60416, union 480832; N'(X) has 2
```
- A random search of 60000 triples in a wider family met nothing above 60176, so it did not find the 60416 either; it bounds nothing.
- **(3) Placements** (`sprime86.py`):
```
placements in all: 182141; the largest bound for S' under a heavy list: 18086
the row: at most 500952 outside sum 0 (3205108 in all), 1002 below 501954
ASSERTED: every placement of every heavy list, and B not heavy, at most 501954
```
- **(4) S′ on multisets** (`t_s86.py`: S′ counted from the definition; Statement C86 for X ∪ Z and Y ∪ Z, (a) with the actual sets, (b), (c) asserted). Three of the lines:
```
Z_15 (M = 5) seed 41 mode heavy: {'multisets': 2500, 'maxS': 6720, 'maxSX': 6720, 'maxSY': 6300, 'maxSZD': 1920, 'min spare SX': 560, 'min spare SY': 90, 'min spare SZ': 240, 'min spare S': 3136, 'XZ full': 962, 'YZ full': 905, 'both full': 263, 'max nXZ small': 0, 'max nYZ small': 0, 'D nonempty': 0}
Z_105 (M = 35) seed 51 mode seven: {'multisets': 1500, 'maxS': 6720, 'maxSX': 6720, 'maxSY': 6300, 'maxSZD': 1800, 'min spare SX': 560, 'min spare SY': 90, 'min spare SZ': 240, 'min spare S': 3136, 'XZ full': 563, 'YZ full': 511, 'both full': 146, 'max nXZ small': 8, 'max nYZ small': 2, 'D nonempty': 0}
Z_1155 (M = 385) seed 52 mode n14: {'multisets': 300, 'maxS': 0, 'maxSX': 0, 'maxSY': 0, 'maxSZD': 0, 'min spare SX': 3000, 'min spare SY': 5544, 'min spare SZ': 1056, 'min spare S': 9952, 'XZ full': 5, 'YZ full': 0, 'both full': 0, 'max nXZ small': 0, 'max nYZ small': 22, 'D nonempty': 0}
```
- End to end (`t_row86.py`):
```
Z_2835 seed 82: {'multisets': 150, 'heavy': 117, 'maxunion': 457848, 'maxIIIo': 35280, 'maxIII': 35280, 'maxSp': 480, 'maxNp': 28872, 'npX': 2, 'minspare': 43104}; 368 s; every assertion of pieces86 held
```
- **(5)** `chk86.py` asserts the arithmetic of the text and the named counts against the outputs.

**Clause by clause:**

| clause | asserted by | met |
|---|---|---|
| C86: cover, E ⊂ II, \|E\| | `pieces86.py` | exact |
| C86: signings of the unions | `t_s86.py`, for X ∪ Z and Y ∪ Z only | — |
| Fact W8 | `t_iii86.py` | 40, 36, 24 met; 6, 4, 0 where the fact has 20, 8, 30 |
| Lemma F86, three bounds | `t_iii86.py` | equality in the built triples of Z_81 |
| III1086: 60176 if N′(X) = ∅ | `iiibound86.py`, `t_iii86.py`, `pieces86.py` | met |
| III1086: 61472 | the same, and `over86.py` | not met; largest is 60416 |
| S1086 (a) | `t_s86.py` | — |
| S1086 (b) | `t_s86.py` (`heavy`, `seven`, `n14`) | 22 met; 8 met for sixteen elements; the 96 not approached |
| S1086 (c) | `t_s86.py`, `pieces86.py` | spare 560 for SX, 90 for SY, 240 for SZ |
| S1086 (d), Theorem | `sprime86.py`, `chk86.py`, `pieces86.py` | largest union counted: 488352 |

## 4. What is used from the texts, and whether I read its proof

- **(P), (G), (H), (F1), (8.2) to (8.8), β(4)**: in the wording of R1066's and R886's "Given". I opened neither Q3 nor N1's proofs; of N1 only the statement of Lemma N.
- **R1066**: Lemmas L622, L10, F, III1066, S1066 with proofs, read; Lemma III1066⁺ with proof, read and not used.
- **R886**: Statement C, Lemma III886, Statements U14 and U16, Lemma S886 with proofs, read.
- **R866**: statements of Fact 3, Lemmas L6, L8, III866; no proof.
- **R1064**: Fact K with its proof. **T18**: statements of Lemmas K6, C18, N18; no proof. N18 is not used.
- **T16**: the statement of Lemma S8 only. Lemma N16 and Remark N16′ I did not open; they enter through R886's Statement U16.
- **T14**: statements of Lemma N14 and Remark N14′; no proof.
- **N24**: the statement of Lemma N24 with table (b) and the definition of "heavy"; no proof. **H24**: its first paragraph and "Given"; no proof.
- **R1084**: the statement of Lemma S1084, for credit.
- The planner's third map and the three common briefs, whole. Nothing of round24d, Z20, U22, the trees bound; no other role's folder, no referee's folder, no `expect…` or `score…` file (directory listings showed such names; I opened none).
- Programs not mine: `exactn.py`; `twenty-four/exactmulti.py`; `twenty-four/recount-ends-1.out` for the twelve pairs.

## 5. Whose is what

- The leads (the frame, 60176, 17010, 20400, the order of attack) are the planner's. The twelve pairs are the coordinator's.
- **Statement C86** is R886's Statement C; III° is R1066's.
- **Fact W8** is in substance T16's Lemma S8. It adds only the numbers for (4,4), (7,1), (5,2,1); its numbers for (5,3), (6,1,1), (3,3,2) are weaker than S8's.
- **Lemma F86** is R1066's Lemma F with a class of eight. Mine: the sum over O(Y) with their own levels, and the bracket with w_Y.
- **Lemma III1086**: the reduction is R886's Steps 1 and 2. Mine: the evaluation, the two numbers, the built triple, the family and the multiset with 60416. That the tree's number "is not a bound" is the map's own word (its part 2.2); that III° exceeds it in this row is my count.
- **Lemma S1086 (a)** is the Rules' (R4) in three pieces; the three pieces and the idea that the third class's sum cuts the 70 or 252 are R1084's Lemma S1084. Mine: the weighted sums in general. (b): the "i_A = i" argument is in R1066's and R886's proofs. (c), (d): formulas of the kind of R1066's FF and R886's a(L, k_X); the table over all placements is mine.
- **Remark B**: the counts are mine; that a class of fourteen can add 1536 at 25 is N24's T⁺.

## 6. What I am least sure of, in the order a referee should attack

1. **The evaluation behind Lemma III1086.** Whether the family `iiibound86.py` goes through covers every configuration: the reduction to one level for O(Y); the three kinds of Y (w_Y ≤ 24 rests on T16's Lemma S8, whose proof I did not read); the numbers of Lemma L622 (4) as put into the program. Only two cases are done by hand.
2. **The theorem leans on T14's Remark N14′.** Without it the sum under (6,6,4,4,4) is 1046 above 501954. A referee should read how (b) takes the 22 from Lemma N14 and the remark, and my reading of Lemma N14's list as a statement about all fourteen elements.
3. **The 96 and 22 of (b) are tested unevenly.** The 22 is met inside a heavy B; no test came near the 96 for sixteen elements. The bounds that carry the theorem use 22·252 and 128·11 at full value.
4. **The two brackets with n′ in Lemma F86** are crude and make most of the 1296. The 240 above the tree's number that do occur come from the first term, not the brackets.
5. **Unions inside one class of B** ((14,4,2,2,2) with Y ∪ Z the class of fourteen, which gives 500952): only the general 34 and 136 are used there.
6. **SY's 2·45** (signings of N′(Y ∪ Z) outside N_5 have fourteen equal signs).
7. **N24 (b) and H24's 17440** are used at full value: 1002 to spare under (14,4,2,2,2), 1482 under (6,6,4,4,4), 8802 if B is not heavy.
8. **All exact counts rest on one set of integer forms.** The floating-point second method covers four multisets only; the counts on triples and of S′ have none.

## 7. What I tried that failed, what is not done, slips of process

- **A false alarm of my own test.** The first run of `t_s86.py` stopped with "Statement C, Y u Z". The cause was in the test: a cache keyed by the address of an array. After the repair every assertion holds; the failed outputs are not kept.
- **My first expectation for the frame was wrong by 96**: I had the program assert 61376; it found 61472.
- **"III° at the tree's number" fails.** I had expected it to hold until the built family had 60416. The exact largest value is not found; the like of R1066's Lemma III1066⁺ would have to bound the two brackets, and I did not try it.
- **I proved Fact W8 before I looked for it** in T16's Lemma S8.
- **Not done:**
  - the exact maximum of the row; I searched no other structure;
  - a sharper S′ through X ∪ Y (eighteen elements), which no bound of mine touches;
  - the row without Remark N14′;
  - a test of (b) on unions of sixteen elements with signings at 35;
  - longer walks with single elements (the two from random digits counted 50 and 40 multisets only);
  - a reading of the proofs of Lemmas L8, S8, N14, Remark N14′, H24's Statement 6 and Lemma N24.
- **Process.** Some outputs are of earlier forms of their programs; the later additions did not change the code those runs went through. One process at a time; three loops of runs went on in the background, one run after the other, while I wrote text. `start-time.txt` was written by the command that made my first program, some minutes after my first command; `end-time.txt` by the command that put the text together. Nothing is left running.

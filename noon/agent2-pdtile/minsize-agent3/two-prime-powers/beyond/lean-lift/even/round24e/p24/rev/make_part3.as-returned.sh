# part 3 of result.md, from the outputs of the runs (every count of a run stands in a line copied from its output)
set -e
blk() { echo; echo '```'; cat "$@"; echo '```'; echo; }
need() { grep -q -- "$1" "$2" || { echo "MISSING: $1 in $2" >&2; exit 1; }; }
for f in lists24p lists_again t-p166-1 t-p148-2 t-p1210-3 t-p166-21 t-p148-22 t-p1210-23 t-m12-1 named-pairs named-rows rows-small t-p166-c12 t-p166-c16 t-p148-c14 t-p1210-k10 t-p1210-c12 chk_first_form look25p build-16-6-2-rec build-16-6-2 build-14-8-2 belowq-main-5 belowq-16-6-2-7 belowq-12-10-2-5 belowq-14-8-2-5 below-main-5 below-16-6-2-5 below-16-6-2-7 below-14-8-2-5 below-14-8-2-7 below-12-10-2-5 below-12-10-2-7; do
  test -s $f.out || { echo "MISSING OUTPUT $f.out" >&2; exit 1; }
  test ! -s $f.err || { echo "NOT EMPTY: $f.err" >&2; exit 1; }
done
need 'all assertions of lists24p.py passed' lists24p.out
for x in 55384 52324 56816 33416 52436 52820 485304 495776 488432 493296 55584 496176 482288 474944 479808 46960 50852 42980 48668 6178 13522 8658 58473 59085 61145; do need "$x" lists24p.out; done
need 'no assertion failed' named-pairs.out
for f in below-16-6-2-5 below-16-6-2-7 below-14-8-2-5 below-14-8-2-7 below-12-10-2-7 belowq-16-6-2-7; do need 'no count above the start was met' $f.out; done
need 'RECOUNTED EXACTLY: the start 3152876 (EQUAL to the fast count); the largest 3154028 (EQUAL to the fast count): +1152' below-12-10-2-5.out
need '(24 ways), 124 fillings counted, 24 above the start; the largest fast count: +864' belowq-14-8-2-5.out; need 'the largest 3161372 (EQUAL to the fast count): +864; 0 single elements' belowq-14-8-2-5.out
need '(360 ways), 498 fillings counted, 360 above the start; the largest fast count: +1152' belowq-12-10-2-5.out; need 'the largest 3154028 (EQUAL to the fast count): +1152; 0 single elements' belowq-12-10-2-5.out
need 'the largest count here EQUALS it' belowq-main-5.out; need 'is DIFFERENT from it (-288)' below-main-5.out; need 'RECOUNTED EXACTLY: the start 3205822' below-main-5.out
for f in t-p166-1 t-p148-2 t-p1210-3 t-p166-21 t-p148-22 t-p1210-23 t-p166-c12 t-p166-c16 t-p148-c14 t-p1210-k10 t-p1210-c12 t-m12-1 rows-small; do need 'no assertion failed' $f.out; done
maxof() { { cat t-$1-*.out | grep -o "the largest count met [0-9]*" | awk "{print \$5}"; grep "^$1:" named-pairs.out | grep -o ": [0-9]* pairs" | awk "{print \$2}"; } | sort -n | tail -1; }
M166=$(maxof p166); M148=$(maxof p148); M1210=$(maxof p1210)
body() {
cat <<'TXT'
## 3. The tests

Every count is exact (the signings bad at each divisor are formed with integer vectors by `tlibp24.bad_table`, which is T22's; the counts of twenty-four elements by the coordinator's `twenty-four/exactmulti.py`), except where "fast count" is said: a fast count (`shapes/fastmulti2.py`) is at least the true number, and what I report from one is recounted exactly. Every run went through the wrapper, one process at a time. **No assertion of a test failed in any run**, and the error file of every run named below is empty (the script that puts this part together checks both). The only assertions that ever failed are two in the first two runs of `lists24p.py`, which held numbers of my wrong first evaluation by hand (part 7); the numbers of the text are those that the program forms, and `lists_again.py` forms them a second time. The programs and outputs are in `round24e/p24/`. The lines in the blocks below are copied from the outputs by that script; I typed no count of a run.

**The programs.** `lists24p.py`: the case lists of the three lemmas, of Remarks 8 and 9, of clause (iii), and the sums of the rows; the fourth column of the three tables is read from the texts; every number of parts 1 and 2 that comes from a list is asserted there. `pairs24p.py WHAT`: for two classes on one modulus, the exact number of pairs; it ASSERTS, for every pair of classes met, (1) that the count is at most the number of the pair's OWN case (by the split levels, the 3-splits, and whether O_K is empty, which is decided from the count), and that this is at most the lemma's number; (2) for each of the two classes the facts that the proofs use (`class_facts`): |O| at most the number of its 3-split (the tables for sixteen, fourteen, twelve; N1's Theorem 5 for ten; Lemma S8 for eight with its M; Lemma K6 for six with its Z_≥), |N′| at most 136, 34, 8, 2, 0, 0, "a signing of O outside N′ is bad only at divisors with v_3 at least the split level" ((P1), Lemma M10 (a), Lemma M12 (a)), |III| ≤ m ((P3)), and |Z_≥| at most the number of Lemma M10 (b) (ten) and of Lemma M12 (b) (twelve). Starts and climb as in T22's `test_pairs22.py` (classes from random trees of 3-splits or from small palettes, then forty steps); with `seed=` or `seedk=` one class is a named multiset and stays. `named24p.py pairs`: named classes; `named24p.py rows`: the three multisets of twenty-four elements. `m12p.py`: classes of twelve built 3-split by 3-split, each put through `class_facts`. `rows_small.py`: Statement C in its general form on sixteen elements. `below24p.py`, `below24q.py`: the look from below with a second level of 5 or 7. `build24p.py`: built multisets of two rows. `lists_again.py`: the three numbers and the rows a second time, with the columns of the tables typed by hand and asserted equal to the columns read by program. `chk_first_form.py`, `look25p.py`: see part 7.

**What is asserted, clause by clause.**

| statement | clause | a program of mine asserts it? | met exactly by a count? |
|---|---|---|---|
| 1. P166 | the list of (3), the numbers of (1), (2), 55384 | `lists24p.py` | - |
| | (1), (2), (3): every pair against the number of its own case | `pairs24p.py p166` (every pair met), `named24p.py pairs` | (1): yes, 46960 (T16's sixteen beside six equal elements); (2), (3): no; the largest count met in any run is @@M166@@ |
| 2. P148 | the lists, 52324 | `lists24p.py` | - |
| | (1), (2), (3) | `pairs24p.py p148`, `named24p.py pairs` | (1): yes, 42980 (T14's fourteen beside eight equal elements); (2), (3): no; the largest count met in any run is @@M148@@ |
| 3. M12 | (a) | `class_facts` (every class of twelve in `m12p.py` and in the runs p1210) | - |
| | (b), the nineteen numbers | `class_facts` | met: (10,2) 504, (8,4) 420, (6,6) 402, (6,4,2) 240, (4,4,4) 216, and 0 for (12), (11,1), (9,2,1), (7,4,1); not met: the ten others (the table of the run `t-m12-1`) |
| 4. P1210 | the lists, 56816, 33416 | `lists24p.py` | - |
| | (i), (ii), (iii) | `pairs24p.py p1210`, `named24p.py pairs` | no; the largest count met in any run is @@M1210@@ |
| 5. Statement C | (C1) to (C4) for classes X, Y, Z of sizes (x, y, 2), on sixteen elements | `rows_small.py` (every multiset met) | (C2) is an equality; (C3): see the run |
| | on twenty-four elements | only on three multisets, `named24p.py rows`: the size of E by the formula, the size of III \ F_0 as twice the pairs counted, and what is left of the whole count against (C3) with N′ counted | from below |
| 6. Theorem | the sums; that the rows allow 58473, 59085, 61145 pairs | `lists24p.py` | - |
| 8. Remark | 55584, 52324, 56816 | `lists24p.py` | - |
| 9. Remark | 52436; 52820 | `lists24p.py`; every pair with K = (6,2,2) and j_K < j_C in the runs made after the remark was written (`t-p1210-k10`, `t-p1210-c12`, `t-p1210-23`, `named-pairs`) is held against it | no |
| used: K6, S8, M10 (b), Theorem 5, the tables, the numbers for N′ | as the proofs use them | `class_facts`, every class met | the tables: see T16, T14, T12; here 2348, 614, 154, 40, 136, 34, 8, 2 occur in the named pairs |

**The case lists** (`lists24p.py`, whole output):
TXT
blk lists24p.out
cat <<'TXT'
The same numbers a second time (`lists_again.py`: the lists written again from the proofs, with the three columns typed from the texts as I read them; asserted equal to the columns read by program):
TXT
blk lists_again.out
need '(10, 2): Lemma M12 504; the largest |Z_>=| met 504 (MET)' t-m12-1.out; need '(8, 4): Lemma M12 420; the largest |Z_>=| met 420 (MET)' t-m12-1.out; need '(6, 6): Lemma M12 402; the largest |Z_>=| met 402 (MET)' t-m12-1.out; need '(6, 4, 2): Lemma M12 240; the largest |Z_>=| met 240 (MET)' t-m12-1.out; need '(4, 4, 4): Lemma M12 216; the largest |Z_>=| met 216 (MET)' t-m12-1.out; need '(8, 2, 2): Lemma M12 282; the largest |Z_>=| met 280 ' t-m12-1.out; need '(7, 3, 2): Lemma M12 42; the largest |Z_>=| met 40 ' t-m12-1.out; need 'the largest |S.| met 24 (the number of (C3): 48)' rows-small.out; need 'the largest |S.| met 32 (the number of (C3): 68)' rows-small.out; need 'the largest |S.| met 0 (the number of (C3): 40)' rows-small.out
need '47472 pairs' named-pairs.out; need '44004 pairs' named-pairs.out; need '40728 pairs' named-pairs.out; need '46960 pairs' named-pairs.out; need '42980 pairs' named-pairs.out
cat <<'TXT'
**The pair lemmas on random and built classes** (`pairs24p.py`; a "count" is one pair of classes counted exactly; every one is held against the number of its own case; the first run was made with the first form of the list program, see part 7):
TXT
blk t-p166-1.out t-p148-2.out t-p1210-3.out
cat <<'TXT'
Second runs with other seeds, made with the final programs (Remark 9's number is the case number where its case occurs):
TXT
blk t-p166-21.out t-p148-22.out t-p1210-23.out
cat <<'TXT'
**The same with one class named and fixed** (the class of sixteen = three times T12's twelve with two pairs in the two other classes modulo 3, 3-split (12,2,2); then the class of sixteen = T16's multiset, 3-split (6,6,4); the class of fourteen = T14's multiset, 3-split (10,2,2); the class of ten = N1's multiset, 3-split (6,2,2), where Remark 9's number is the case number when the class of twelve splits later; the class of twelve = T12's multiset, 3-split (8,2,2)):
TXT
blk t-p166-c12.out t-p166-c16.out t-p148-c14.out t-p1210-k10.out t-p1210-c12.out
cat <<'TXT'
**Named pairs** (`named24p.py pairs`; each line gives the pair, its count, its case with the case's number, and for both classes what `class_facts` counted):
TXT
blk named-pairs.out
cat <<'TXT'
**Lemma M12 and the class of twelve** (`m12p.py`; each class is noted under the 3-split that it has; "(MET)" where the largest |Z_≥| met is the lemma's number):
TXT
blk t-m12-1.out
cat <<'TXT'
**Statement C on sixteen elements** (`rows_small.py`):
TXT
blk rows-small.out
cat <<'TXT'
**The three rows: the best multisets known** (`named24p.py rows`; twelve pairs on Z_8505 from `twenty-four/recount-ends-1.out`; the whole count is exact; "the map" is the planner's number):
TXT
blk named-rows.out
cat <<'TXT'
### From below: a second level of 5 and of 7

`below24p.py ROW P` lifts the multiset to Z_(n·P) so that every class modulo P is one class modulo P² (the start: asserted to have the count on Z_8505 for the three rows), and then only adds multiples of the old modulus to elements: no bad signing of the start is lost, the first split stays, and what comes in is bad at divisors with P². It counts (1) one class modulo P at a time: all fillings with digits at the second level if the class has at most four elements; otherwise one element moved, one pair moved, and two pairs broken with four digits other than 0; (2) the best fillings of the classes together; (3) a walk.

**A test of the program on the known case**: the record of the main row reduced modulo 93555 (ten pairs and four single elements), P = 5. With one class filled at a time the first form of the program finds nothing above the start:
TXT
blk below-main-5.out
cat <<'TXT'
The record needs both of its classes of six modulo 5 filled at once: each has the digits 4, 4 on its two single elements and 0, 1 and 2, 3 on its two pairs (`look25p.py`, below). `below24q.py` is the program with three things added: step (2) also takes every two classes at once, each with one of its fillings that has all P digits; for P = 7 it also breaks three pairs with the six digits other than 0; and in a class of at least P pairs it deals the pairs whole to the digits so that every digit has a pair (the shape that the walk of `below24p.py` met in the row (12,10,2), see below). On the known case it gives:
TXT
blk belowq-main-5.out
cat <<'TXT'
**The three rows**, first with `below24p.py` (the walk of the fifth run met a count above the start: the row (12,10,2) with a second level of 5):
TXT
blk below-16-6-2-5.out below-16-6-2-7.out below-14-8-2-5.out below-14-8-2-7.out below-12-10-2-5.out below-12-10-2-7.out
cat <<'TXT'
In the multiset of that run the class of twelve modulo 5 has the residues 13, 13, 18, 18, 18, 18, 23, 23, 3, 3, 8, 8 modulo 25 (looked up from the multiset printed above): one full group (4,2,2,2,2) at the second level of 5. Then with `below24q.py`, which has that shape among its fillings, for the two rows with a class of at least five pairs modulo 5, and for (16,6,2) with P = 7, where the class of eight modulo 7 can have all seven digits (in none of the three multisets do two classes have at least five elements modulo 5 or seven modulo 7, so the step for two classes counts nothing):
TXT
blk belowq-12-10-2-5.out belowq-14-8-2-5.out belowq-16-6-2-7.out
cat <<'TXT'
**Built multisets of the rows (16,6,2) and (14,8,2)** (`build24p.py`: X a class of sixteen or fourteen, Y three or four pairs in one class modulo 35 that part at one level L of 3, Z one pair; every residue of Y and of Z modulo 35 and every L from 2 to 5. First with X the class of sixteen of the best multiset known of the row, which is of this form, so that it is among those counted; then with X = three times T16's sixteen and X = three times T14's fourteen, the classes with the most pairs in the named pairs above):
TXT
blk build-16-6-2-rec.out build-16-6-2.out build-14-8-2.out
cat <<'TXT'
How the record lies at 25 (`look25p.py`, a look, no count):
TXT
blk look25p.out
cat <<'TXT'
The check for the first run (`chk_first_form.py`):
TXT
blk chk_first_form.out
cat <<'TXT'
**What the tests do not reach.** (1) No lemma number is met: the largest counts of all runs are @@M166@@ of 55384, @@M148@@ of 52324 and @@M1210@@ of 56816 (of 52820 with Remark 9); of the case numbers only those of the case "O_K empty" of P166 and P148 are met. So the tests cannot tell how near the lemmas' numbers are to the truth (each top case adds the largest numbers of two kinds of pairs; I expect the truth below them [guessed]). (2) The climbs are random and not exhaustive; the classes with the largest |O_C| (T16's, T14's, T12's multisets) enter through the named and the seeded runs, and the largest counts of the random runs are below those (see the blocks). (3) Lemma M12 (b): for the 3-splits with a single element, (10,1,1), (8,3,1), (6,5,1), no class with a signing of sum 0 in II was met at all (the lemma has 92, 78, 80 there), and for (9,3), (7,5), (6,3,3), (5,5,2), (5,4,3) the counts stay far below; the numbers of (10,2), (8,4), (6,6), (6,4,2), (4,4,4) are met exactly, and those of (8,2,2), (7,3,2) within 2. (4) The tables of T16, T14, T12 are tested only as far as the classes met go (their own texts have the tests by 3-split). (5) Statement C on twenty-four elements: three multisets; on sixteen elements the largest |S′| met are 24 of 48 and 32 of 68, both on named multisets, and 0 of 40 for (8,6,2). (6) From below: a look and no search (part 6, item 8).
TXT
}
body | sed -e "s/@@M166@@/$M166/g; s/@@M148@@/$M148/g; s/@@M1210@@/$M1210/g"

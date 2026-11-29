"""Second step: the status paragraph at the head, "By the referee's report" in section 3, three small lines of
sections 4, 6, 8, and the last section "Changes after the referee's report", written from the list of step one."""
import pickle, subprocess
p = '/home/agent3/lean/lift-check/even/kwall/w1/result.md'
s = open(p).read()
log = pickle.load(open('/home/agent3/lean/lift-check/even/kwall/w1/apply_referee.log.pickle', 'rb'))
def rep(num, place, old, new):
    global s
    assert s.count(old) == 1, (num, place, s.count(old), old[:80])
    s = s.replace(old, new)
    log.append((num, place, old, new))
now = subprocess.check_output(['date', '-u', '+%H:%M']).decode().strip()
# ---- small lines
rep(9, '§4, the item on `keven/e1`',
    "- `keven/e1/result.md`: read §1 and the proofs of Lemmas 1, 2, 3a and of Theorem A (a);",
    "- `keven/e1/result.md` (the refereed text is `result.final.md`; the two files are identical by `cmp`): read §1 and the proofs of Lemmas 1, 2, 3a and of Theorem A (a);")
rep(9, '§4, "Not opened"',
    "- Not opened: `kconst/two`, `kconst/combination.md`, `keven/e2`, `keven/e3`, `quarter/two`;",
    "- Not opened: `kconst/two`, `kconst/combination.md`, `keven/e2` (the brief names it; so Lemma A was not looked for there, as the referee notes), `keven/e3`, `quarter/two`;")
rep(8, '§6, item 1',
    "1. Theorem 6's numbers come from one program (x̄*(10)",
    "1. Theorem 6's numbers came from one program when the text was returned (since then the referee's own program gives the same eleven values) (x̄*(10)")
rep(3, '§8, the list of files',
    "`wall_check.py` (`wall_check-30-U0183225.out`, `wall_check-30-U0422.out`, `wall_check-U0183225.out`), `result.md`.",
    "`wall_check.py` (`wall_check-30-U0183225.out`, `wall_check-30-U0422.out`, `wall_check-U0183225.out`), `result.md`. After the referee's report: `after_referee.py` (`after_referee-U0183225.out`, `after_referee-U0422.out`), `apply_referee.py`, `apply_referee2.py` (the edits of §9, made from one list of old and new wordings), `result.as-returned.md` (the text as returned, read-only, not mine to write).")
# ---- (3) section 3
block = (
"- **By the referee's report** (`../report-referee-w1.md`, its §4; programs of its own, exact counts over every signing; I ran none of them and give its counts with their kinds as it gives them):\n"
"    - *Theorem 6, sixteen to twenty-two elements: 11,300 multisets*, by kind: `ns5` (full group of 5, no single element, subclasses of two to eight) 2,050; `ns7` (the same for 7, subclasses of two to six) 2,050; `tri` (no single element, subclasses of three or five and one even subclass at the cube classes) 900; `two` (5 and 7 live at once) 2,050; `deep2` (two live levels of 5) 2,050; `deep3` (three live levels of 5 on Z_375, twenty-two elements) 150; `heavy` (single elements and one heavy subclass in the shape of Theorem A's equality) 2,050. By size: 5,300 of sixteen, 3,300 of eighteen, 1,700 of twenty, 1,000 of twenty-two. In them: 15,700 live levels, P(L) > 0 in 11,449; 2,350 deeper live levels, P(L) > 0 in 1,187; 15,700 full groups, 11,650 of them without a single element; two primes live in 2,050 multisets, both events positive in all of them. And ten to fourteen elements: 16,000 multisets in eight runs of 2,000 (`ns5` and `heavy` at ten, twelve, fourteen; `two` and `deep2` at fourteen). Checked on each multiset: P(bad at some 3^i, i ≥ 1, σ ≠ 0) ≤ ξ*(n); x̄ ≤ x̄*(n); Lemma P's cover; for every live level of a prime ≥ 5 and every full group there, P(L, σ ≠ 0) ≤ λ with σ and P(L) ≤ λ without; for every deeper live level the deep-level bound; x̄ ≤ the sum of the bounds used. No failure.\n"
"    - *How close each rule comes* (largest P/bound met, and where): (S) at q = 5: 1 (equality), sizes (12,1,1,1,1): 231/16384, also (14,1,1,1,1), (16,1,1,1,1); (E2), all pairs, σ ≠ 0: 1 (equality), five pairs: 1/512, seven pairs: 1/8192; (M3) with σ ≠ 0: 0.78, sizes (5,3,3,3,2): 135/16384 against 347/32768; (S) at q = 7: 0.75, sizes (4,1,…,1), ten elements: 3/512 against 1/128; deeper level: 0.53, eighteen elements: 17/8192 against 1/256; (P) at q = 7: 0.05, sizes (3,3,3,3,3,3,2): 729/524288 against 121/4096. In its words: \"The crude rules for q = 7 without single elements are far from the truth in everything I built, as the author says.\"\n"
"    - *Lemmas A to D and Theorem 5* (the second instance's programs; counts from its report). Single multisets: 2,236,735 exhaustive (six on Z_9, Z_15, Z_27, Z_45; eight on Z_9, Z_15; ten on Z_9) and 165,100 random or structured; checks on each: Lemma A level by level, z = c_n at depth ≥ 1, y = 0 for n ≤ 8, Lemma C for each u, x ≤ 1/32 and x = x̄ for six and eight; for six elements x = 1/32 exactly when a recogniser written from the wording of (α), (β), (γ) says so: 241,005 / 6,778 / 1,505 met, never two at once. Pairs, Lemma D with the true h, x, y, z: 20,162,400 pairs in 111 runs, sizes from (2,6) to (12,12), on eleven moduli; both depths 0: 3,585,494; one 0: 9,579,372; both ≥ 1: 6,997,534; the last term positive in 1,373,197. *Negative controls:* under the wrong naming the inequality fails in 2,423,153 pairs, and without the last term in 285,648 (counted in its second run only). In the referee's words: \"So the tests can see a wrong statement.\"\n"
"    - *What this adds to the reach of my tests.* Mine reach twenty elements for Theorem 6 (2,790 multisets of sixteen to twenty), two live levels of one prime, and at q = 7 without single elements only seven pairs and the sixteen-element shapes; my pair tests have 380,000 pairs and no negative control. The referee's reach twenty-two elements, three live levels (150 multisets), full groups without single elements at q = 5 and q = 7 with subclasses up to eight and six, two primes live at once, 20,162,400 pairs, and they show that a wrong naming or a missing last term in Lemma D would have been seen. Still untested, in its words: \"Theorem 6 is not tested from twenty-four elements on; nor for full groups of 11 or 13; nor for three live levels other than the 150 multisets of `deep3`.\"\n")
anchor = "- NOT tested: Theorem 6 from twenty-two elements on;"
assert s.count(anchor) == 1
s = s.replace(anchor, block + anchor)
log.append((0, '§3, a new item before "NOT tested" (addition asked for by the coordinator, point (3))', '(nothing)', '(the item "By the referee\'s report", four sub-items; not repeated here)'))
# ---- (2) head
head = (
"**Status after the referee's report (added 28 November 2026, " + now + " UTC).** One fresh instance, briefed as a referee and, by the message that told me of it, briefed to assume that the text is wrong, has read the text as it was returned (`../report-referee-w1.md`; its programs are in `../referee-w1/`; the returned text is kept as `result.as-returned.md`). A second instance working for it did Lemmas A to D and Theorem 5 (`../referee-w1/abcd/report.md`). Its verdict, in its words: \"I found no gap in any proof and no multiset or pair that breaks a claimed inequality. My own program, written from the text's rules, reproduces all eleven values of Theorem 6's table. The required changes are three credits in §5, one \"Given\" line, two decimals not rounded up, and wording.\" Its nine required changes are made; each is listed with its place, the old and the new wording in §9, \"Changes after the referee's report\". **The referee has not yet read them.** Not read or not checked by it, in its words (its section 5, shortened): \"`quarter/one`: I read the statements of Theorems A, B, Q and Lemma R and the two output files; not their proofs\"; \"`quarter/three`: I read §0 to §3, Theorem 6, the proof of β(6), the proof of β(8) as far as case (a) of L_5, and Remark 6.1. Not the rest of the proof of β(8), not Theorem 7\"; \"`kconst/three`, `kconst/one`, `e1`'s Lemma 3a: read by the second instance only (the statements; Lemma 3a's proof once). Theorem 2 (0)'s proof was not read\"; \"The author's programs: I read `w1_bounds.py` whole, after my table agreed. I did not read `test_w1.py`, `test_deep.py`, `test_extra.py`, `count_met.py`, `values68.py`, `wall_check.py`, and reran none of them\"; \"Theorem 6 is not tested from twenty-four elements on; nor for full groups of 11 or 13; nor for three live levels other than the 150 multisets of `deep3`\"; \"Lemma B's 0.014671 is not tested beyond y = 1/512\"; \"Statement 7: arithmetic only. The recursion's form and the bound t_1 ≤ c_2(1 − c_1) were not checked.\" What its tests add to mine is in §3 (\"By the referee's report\").\n\n")
anchor = "**Status (of the text as returned).**"
assert s.count(anchor) == 1
s = s.replace(anchor, head + anchor)
log.append((0, 'head, a new first paragraph "Status after the referee\'s report" (addition asked for by the coordinator, point (2))', '(nothing)', '(the paragraph; not repeated here)'))
# ---- the last section
names = {1: 'three credits in §5, and §4 on what I had read', 2: "Lemma C's \"Given\"", 3: 'the table of Theorem 6 at 26, 28, 30', 4: "the paragraph on the brief's error",
         5: "Lemma D's form with bounds", 6: "Theorem 5's wording", 7: 'wording in the proof of Theorem 6', 8: 'the status line and the row "largest x̄ seen"', 9: 'Lemma B and the smaller credits',
         0: 'additions asked for by the coordinator (not among the nine)'}
def show(t):
    if '\n' in t.strip('\n') or t.lstrip().startswith('|'):
        return '\n\n~~~\n' + t.strip('\n') + '\n~~~\n'
    return '\n\n> ' + t.strip() + '\n'
out = ["\n## 9. Changes after the referee's report (28 November 2026, made by " + now + " UTC)\n\n"
       "The referee's report is `../report-referee-w1.md`; its nine required changes are made, under its numbers, word for word where it gives words. No statement, constant or proof step is changed beyond them, with these exceptions that the changes themselves bring: the three values of Theorem 6's table at 26, 28, 30 are now exact fractions (they are slightly BELOW the values my program had, see change 3; statement 7's numbers do not change); in Lemma D the deeper multiset is called e instead of d; the row of decimals is rounded up throughout. What I checked myself before writing: the three places of `quarter/three` (change 1); the three exact fractions, the counts 78 and 45, the example on Z_45 and \"c_r + x̄*(r) ≤ 5/16\" (`after_referee.py`); that `keven/e1/result.md` and `result.final.md` are identical; the place \"The layer event\" in `e1`. What I took from the report without repeating it: its recomputation of h* with the texts' bounds alone (change 2); \"h*_s ≤ c_s for every even n ≤ 100\" (change 5); its larger values of x̄ (change 8); all the counts of its tests (§3). The programs (`w1_bounds.py`, `wall_check.py`, the tests) are untouched: they still call the deeper multiset d and still read the decimals of ξ*. Each change below: place, old wording, new wording. The referee has not read them.\n"]
for num in (1, 2, 3, 4, 5, 6, 7, 8, 9, 0):
    items = [l for l in log if l[0] == num]
    out.append("\n**" + (str(num) + ". " if num else "") + names[num][0].upper() + names[num][1:] + ".**\n")
    for k, (_, place, old, new) in enumerate(items, 1):
        out.append("\n" + (str(num) if num else "+") + "." + str(k) + " *Place:* " + place + ". *Old:*" + show(old) + "\n*New:*" + show(new))
s = s.rstrip('\n') + '\n' + ''.join(out)
open(p, 'w').write(s)
print('replacements and additions listed:', len(log), {k: sum(1 for l in log if l[0] == k) for k in range(0, 10)}, 'time', now)

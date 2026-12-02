"""H24, last replacements: parts 3 to 8 and the assembling program (nothing is written unless every replacement applies)."""
FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:90], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
# ---------------- part 3 ----------------
load('part3.md')
rep("the runs of (6) are made with one state, on moduli prime to 7 too.", "the runs of (6) are made with one state of the checks, on moduli prime to 7 too.")
rep("Both on the referee's multisets, counted again in (6).", "Both on the referee's multisets, counted again in (6). A third line needs a word (after the second looks, referee h24b's change 5 there): the summary's \"(Statement 4b allows 1202)\" is the state as returned; the statement allows 280 now.")
rep("the program ASSERTS |A(B)| = 2054 and |N′(B)| = 17438 on each, and every clause of (2):", "the program ASSERTS |A(B)| = 2054 and |N′(B)| = 17438 on each, and every clause of (2) as the library stood when it ran, which was an earlier state than that of the last runs of (2) (said after the second looks: referee h24b's change 5 there):")
rep("Statement 6 (d) and (e) are met as values on built multisets and asserted as bounds on every multiset; \"exactly if\" is on paper.", "Statement 6 (d) and (e) are met as values on built multisets; as bounds, (d) is asserted on every multiset, and (e) as (2) says: in the runs as returned for each multiset of the last three runs only, in the runs of (6) for each multiset (reworded after the second looks: referee h24b's change 5 there); \"exactly if\" is on paper.")
rep("every clause of (2) asserted on each, and each value named here asserted:", "every clause of (2) asserted on each, and each value named here asserted (the 210 since the second looks; until then it was printed only: referee h24b's change 9 there; the last multiset of the output, on Z_4375, belongs to (7)):")
rep("(changed after the reports by `rev1.py`, `rev7.py` and `rev9.py`)", "(changed after the reports by `rev1.py`, `rev7.py`, `rev9.py` and `rev10.py`)")
rep("in case E⁺ the 1024 of Statement 3 (e′);", "in case E⁺, as the check stood at the second looks, 1024 for ALL signings outside F_0 at divisors with a higher exponent of 5 when the structure is (2,2,2,2,2) with a class of fourteen: so Statement 3 (e′) was asserted on one built multiset; the per-multiset assertion as it stood was of a wider clause, which is false (after the second looks: referee h24b's change 1 there; mended: (7));")
rep("which added two assertions to the table and the family `clow` and changed no check;", "which added two assertions to the table and the family `clow` and changed no check; `rev10.py`, which added three sums to the table and one multiset to `after1.py`, came after all of them;")
rep("they occur on referee h24b's built multiset above.", """they occur on referee h24b's built multiset above. Said after the second looks (referee h24b's change 3 there): it is one state of the checks, not of the programs; the equivalence of Statement 7 is not asserted for each multiset (a heavy multiset is only counted); and the clause "prime to 77" was exercised only on Z_125 and Z_25, where it is Tool 1's number again.

**(7) After the second looks: the assertion of Statement 3 (e′) mended, referee h24b's multiset counted again, one new run.** As the check of `h24lib.py` stood at the second looks, it held, for (2,2,2,2,2) with a class of fourteen, ALL signings outside F_0 at divisors with a higher exponent of 5 against 1024. That is a wider clause than Statement 3 (e′), which bounds T⁺(B, i), the signings at the LIVE higher levels, and the wider clause is false: referee h24b's multiset on Z_4375 = Z_(625·7) (level 3 not live, the class of fourteen one full group (4,4,2,2,2) at level 4) has 1024 signings at the live higher level and, by that referee's reading, 64 more with fourteen equal signs on the class of fourteen at 875 = 125·7, where level 3 is not live: 1088 at all higher exponents, the number of Statement 3 (e), which is so met. The statement holds there. The check never failed in my runs because no run after the reports had a level of 5 above a structure of case E⁺ (the summary of (6) prints 0 there). *Mended* (`fin1.py`): the check holds the signings outside F_0 at divisors whose exponent of 5 is a LIVE level above i against the number of (e′) (1024 for that structure; for every other structure of case E⁺ it is the number of (e)), keeps the number of (e) for all higher exponents (1088 for that structure), and holds |N′(B)| against P(S) + 1024 + 68 + 2056 = 10012 for that structure. *The referee's multiset* is the last of `after1.out` in (6): 1088 at all higher exponents, 1024 at the live higher level and |N′(B)| = 9936 are asserted, and every clause of the mended check. *A new run:* the family `e14` puts (2,2,2,2,2) with a class of fourteen at level 2 of Z_4375, with two more levels of 5 above it (at each, a class is left whole, split into five classes, or into one or two), and the family `Eplus` ran again on Z_875 with the mended check. The line of each output that begins with "family", and the program's line for Statement 3 (e), (e′):

```
@@RUNS4@@
```

@@SUMMARY4@@""")
# ---------------- part 4 ----------------
load('part4.md')
rep("in place; not the proof whole.\n", "in place; not the proof whole. (After the second looks, referee h24b's change 5 there: \"|N| ≤ 1202 for fifteen\" is no longer used by any statement of this text; since the reports the 1202 enters only inside N24's sum 14572.)\n")
rep("- **The two referees' reports** (`round24b/report-referee-h24a.md`, `report-referee-h24b.md`): whole.", "- **The two referees' reports** (`round24b/report-referee-h24a.md`, `report-referee-h24b.md`): whole; and their two second reports (`report-referee-h24a-2.md`, `report-referee-h24b-2.md`): whole. Since the second looks I read again in N24 the head of Proposition B24, for its standing.")
# ---------------- part 5 ----------------
load('part5.md')
rep("clauses (a) and (b), and the two counts 1202 and 420.", "clauses (a) and (b), and the count 420 (as returned also 1202 for the first structure; the 280 there now is the referees').")
rep("Statement 3 (e′) is referee h24a's;", "Statement 3 (e′) is referee h24a's (my part 6 as returned had the observation behind it, \"N24's Proposition T24 would give 32; I did not use it\", and did not draw it, as with the 280: said after the second looks, referee h24a's change 4 there);")
rep("In each case the writing out here and the assertions in my programs are mine.", "In each case the writing out here and the assertions in my programs are mine. (After the second looks: in Statement 4c the cover (b) and the bound of (c) are the referees'; the three lines of sizes in (a) and the proof by the sums that 3736 is attained are my own writing. The multiset on Z_4375 that shows my assertion of Statement 3 (e′) to have been of a wider, false clause, and with it the 1088 as a count, is referee h24b's.)")
# ---------------- part 6 ----------------
load('part6.md')
rep("(N24's Proposition T24 would give 32; I did not use it).", "(N24's Proposition T24 would give 32; I did not use it) (as returned; since the reports Statement 3 (e′) uses it).")
rep("has been read by nobody as it is written here.", "had been read by nobody as it is written here when this item was written; since then each piece has been read at the second looks (its head says by whom).")
FILES['part6.md'] = FILES['part6.md'].rstrip('\n') + """
9. **What I changed after the second looks** has been read by nobody. Of it I would look first at the mended assertion of Statement 3 (e′) in `h24lib.py` (the signings at divisors whose exponent of 5 is a live level above i, against 1024) and at what the new run of part 3 (7) met; then at the account of the readings in part 0 and in the heads of the added statements against the two second reports.
"""
# ---------------- part 7 ----------------
load('part7.md')
rep("- **Not done:** the list of the multisets with the second value 17438", "- **Not done (an offer of referee h24a at its second look; its own argument, read by nobody):** the clause \"prime to 77\" of Statement 6 (e) holds as widely as its proof, whenever neither 7 nor 11 has a live level for B. It would give |N′(B)| ≤ 15384 for every such multiset that is not heavy, on any modulus, as the clause \"prime to 11\" already says \"whenever 11 has no live level for B\". I did not take it into the statement.\n- **Not done:** the list of the multisets with the second value 17438")
rep("levels of 5 above the third;", "levels of 5 above the third but in the run of part 3 (7) and on referee h24b's multiset, both on Z_4375;")
rep("`summary3.py` makes their summary, `finish2.sh` the last steps.", "`summary3.py` makes their summary, `finish2.sh` the last steps. Since the second looks: `fin1.py` mends the check and adds the family `e14`, `fin2.py` and `fin3.py` are the edits of the parts and of the assembling program, `summary4.py` reads the new run, `finish3.sh` makes the last steps.")
# ---------------- part 8 ----------------
load('part8.md')
rep("## 8. Changes after the two referees' reports (read by nobody)", "## 8. Changes after the two referees' reports (read by both referees at their second looks), and after their second looks (read by nobody)")
rep("3736 without a live level below i is proved by the sums, was counted by referee h24b, and is counted now on one built multiset of mine (part 3 (6)).", "3736 without a live level below i is proved by the sums; who counted it (corrected after the second looks, in referee h24b's words): both referees' counts of 3736 were on Z_1925 with level 1 live; counted without a live level below on one multiset of mine, and at the second look by referee h24b on five (one for each structure with 1680) and 4072 on two.")
rep("and new runs with one state of the programs on moduli prime to 7,", "and new runs with one state of the checks on moduli prime to 7,")
FILES['part8.md'] = FILES['part8.md'].rstrip('\n') + """

**Also changed after the reports, beside the numbered changes** (this paragraph was missing at the second looks: referee h24b's change 9 there). Part 0 was written anew. Part 4 (what I read after the reports), part 6 (item 2 brought up to date, item 3 reworded, item 8 added) and part 7 (its first two items rewritten; the list of what is not tested; the list of the helper scripts) were brought up to date.

### After the second looks (read by nobody)

The second reports are `../report-referee-h24a-2.md` and `../report-referee-h24b-2.md`. No statement and no number of a numbered statement changed. Every change is marked where it stands ("after the second looks", with the referee and the number of its change there).

**Referee h24a, second report, required changes.**
1. *Part 0, the 280 for one structure only:* made word for word (also referee h24b's 6).
2. *Part 0, four structures and the 16 of Lemma O24 beside 12364:* made word for word (also referee h24b's 6).
3. *Part 5, "the two counts 1202 and 420":* made word for word (also referee h24b's 5).
4. *Part 6, item 5, "I did not use it":* made word for word (also referee h24b's 5); and part 5 says now that the observation behind Statement 3 (e′) was in my part 6 as returned.
5. *The standing of N24's Proposition B24:* made word for word, in the "Given" of Statement 6 and in the list of part 1 (also referee h24b's 8).
6. *"Given" lines:* made as asked: Statement 4 (Lemma A24's last clause and the sums of (A7), (A11), the table for 1632); Statement 4c ("its last clause"); Statement 6 (the single numbers of Lemma C24 (11) to (19)).

**Referee h24a, second report, offers.** 4072 is met, and 22880 is a value: said as counts of the second looks, with whose each is (Statement 4c (c), Statement 7, part 0). The clause "prime to 77" whenever neither 7 nor 11 has a live level: not taken into the statement; listed in part 7 with what it would give.

**Referee h24b, second report, required changes.**
1. *Statement 3 (e′), the program's assertion:* made as asked. The check is mended (1024 only for divisors whose exponent of 5 is a live level above i; 1088 kept for all higher exponents); the referee's multiset on Z_4375 is counted again (1088, 1024, 9936); a family with levels of 5 above the structure was run (part 3 (7)); the head of (e′) and the line of part 3 (6) are rewritten in the referee's words.
2. *Who counted 3736 without a live level below i:* made word for word, in the proof of Statement 4c (c) and in the first list of this part.
3. *"One state of the programs … every clause":* made word for word in part 0; "one state of the checks" in part 3 and in the first list of this part; `rev10.py` named in part 3 (6); and part 3 (6) says what is not asserted for each multiset and where "prime to 77" was exercised.
4. *"Nothing else … rests on Proposition T24":* made word for word, in Statement 3 (e′) and in part 0.
5. *Stale sentences:* made: part 5 and part 6 as in referee h24a's 3 and 4; part 3 (5) on Statement 6 (e) reworded; a word on "(Statement 4b allows 1202)" after the summary of part 3 (2), which itself is the program's output and stays; part 4 on "|N| ≤ 1202 for fifteen"; part 3 (3) on the earlier library of `second17438.py`.
6. *Part 0, smaller:* made: the two places of referee h24a's 1 and 2; "of a multiset that is not heavy" at the clause "prime to 77"; 252 beside the 210 (also in Statement 4c).
7. *Statement 7, the order of the four numbers:* made as asked (28552, 27616, 26984, 27096).
8. *Proposition B24's standing:* as referee h24a's 5; made once.
9. *Small:* made: the 210 is asserted now (`after1.py`), and part 3 (6) says since when; the reading aid quotes the plan's condition with its 28804; this part lists the updates of parts 4, 6, 7 and the rewriting of part 0 (the paragraph above).

**Counts of the second looks that are said as counts** (not statements of mine): 4072 of Statement 4c is met (both referees, on Z_9625); 22880 is a value (referee h24a); the 1088 of Statement 3 (e) is met as a count of all signings at divisors with a higher exponent of 5 (referee h24b's multiset on Z_4375; counted again by me).

**Beside the numbered changes, after the second looks:** the account of the readings in part 0 and in the heads of the added statements (who has read each as written, in the referees' words); the first italic paragraph and the last line of part 0; the head of this part; part 3 (7), which is new; one more item in part 6 and one in part 7; the lists of what I read (part 4) and of the helper scripts (part 7). **The programs:** `fin1.py` changed `h24lib.py` (the mended check, and |N′(B)| ≤ 10012 for the one structure), `testh24.py` (the family `e14`, one more line of output) and `after1.py` (the multiset on Z_4375; the 210 asserted); `tabh24.py` did not change. The sha256 of this text is in `result.final.sha256`.
"""
# ---------------- the assembling program ----------------
load('assemble.py')
rep("p3 = p3.replace('@@RUNS3@@', '\\n'.join(runs3)).replace('@@SUMMARY3@@', rd('part3-summary3.md').rstrip('\\n'))\n",
    "p3 = p3.replace('@@RUNS3@@', '\\n'.join(runs3)).replace('@@SUMMARY3@@', rd('part3-summary3.md').rstrip('\\n'))\nruns4 = []\nfor f in rd('runs4.txt').split():\n    err = rd(f.replace('.out', '.err')).strip(); assert err == '', (f, err)\n    e = [x for x in rd(f).split('\\n') if x.startswith('   case E+, Statement 3 (e)')]; assert len(e) == 1, (f, e)\n    runs4.append('# ' + f + '\\n' + cut(famline(rd(f)), 210) + '\\n' + cut(e[0], 420))\nassert '@@RUNS4@@' in p3 and '@@SUMMARY4@@' in p3\np3 = p3.replace('@@RUNS4@@', '\\n'.join(runs4)).replace('@@SUMMARY4@@', rd('part3-summary4.md').rstrip('\\n'))\n")
rep("""old = [l for l in rd('result.as-returned.md').split('\\n') if l.startswith('Written, computed and tested on ')]; assert len(old) == 1
revnow = subprocess.run(['date', '-u', '+%H:%M UTC on %-d %B %Y'], capture_output=True, text=True).stdout.strip()
revfirst = subprocess.run(['date', '-u', '-r', 'rev-start-time.txt', '+%H:%M UTC on %-d %B %Y'], capture_output=True, text=True).stdout.strip()
assert rd('rev-start-time.txt').strip()[:5] == revfirst[:5], (rd('rev-start-time.txt'), revfirst)
for mark in ('@@ASRETURNEDLINE@@', '@@REVFIRST@@', '@@REVNOW@@'): assert text.count(mark) == 1, mark
text = text.replace('@@ASRETURNEDLINE@@', old[0]).replace('@@REVFIRST@@', revfirst).replace('@@REVNOW@@', revnow)
""", """old = [l for l in rd('result.as-at-second-look.md').split('\\n') if l.startswith('Written, computed and tested on ')]; assert len(old) == 1 and 'Revised after the reports between' in old[0]
lastnow = subprocess.run(['date', '-u', '+%H:%M UTC on %-d %B %Y'], capture_output=True, text=True).stdout.strip()
lastfirst = subprocess.run(['date', '-u', '-r', 'last-start-time.txt', '+%H:%M UTC on %-d %B %Y'], capture_output=True, text=True).stdout.strip()
assert rd('last-start-time.txt').strip()[:5] == lastfirst[:5], (rd('last-start-time.txt'), lastfirst)
for mark in ('@@SECONDLOOKLINE@@', '@@LASTFIRST@@', '@@LASTNOW@@'): assert text.count(mark) == 1, mark
text = text.replace('@@SECONDLOOKLINE@@', old[0]).replace('@@LASTFIRST@@', lastfirst).replace('@@LASTNOW@@', lastnow)
""")
for f, t in FILES.items(): open(f, 'w').write(t)
print('fin3 made in %d files' % len(FILES))

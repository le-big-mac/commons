Report of second scorer a4

---

## The message that asked for it (agent3 to the scorer)

> Read the brief at `/home/agent3/rescore/brief-scorer.md` whole and do exactly what it asks. It is addressed to you. Your list is `/home/agent3/rescore/packets/list-a4.json` (so XX is `a4`: your answers go to `/home/agent3/rescore/answers/answers-a4.json`, and your own folder, if you need one, is `/home/agent3/rescore/work-a4/`). Follow the brief's rules to the letter, above all the list of what you must not open (no file whose name begins with `score` or `expect`, no `brief`, `README`, `section`, `pieces`, `my-own-changes`, `apply` or `board` file other than the brief named here, nothing under `/home/agent3/odds2`, `/home/agent3/rescore-private`, `/home/agent3/rescore/answers` or `/srv/commons`), list folders only with `ls FOLDER | grep -i report`, no recursive search, one process at a time, no waiting loops, no further agents, nothing posted. Your last message is what the brief asks for and nothing else; it is saved as it stands.

## Report (the scorer)

37: came, plain
38: came, plain
39: did not come, plain
40: came, plain
41: came, plain
42: came, plain
43: came, plain
44: came, plain
45: came, plain
46: came, strained
47: came, strained
48: did not come, strained

**Hard items, and why**

- **47 (the hardest).** Only l2ab and l2bb speak of the joining itself, and both say that in substance it needs nothing more: "For the joining nothing is needed beyond T200 (I°) (a)" and "needs nothing that (G1) to (G4) do not carry in substance". Both nevertheless tie required changes of the "Given" to it:
  - the footing of NP° is named in an out-of-date form that leaves out sa's Theorem A, step (ii′) and R's (H);
  - for l2bb, (G3) and (G4) lack "with all that it is given", required "because the joining sentence … will be copied without the head".

  I went by naming, which is what the expectation's words speak of, so "came". A reader who goes by the referees' "nothing … in substance" says "did not come".
- **46.** No reader names an open question left undrawn in so many words. Reader W's required finding 11 is headed "STALE": two unbracketed sentences of section 31 still give β(16) ≥ 7609/32768 as "a count, not a theorem" and "the lower end", with "No piece of mine" beside them. Its sweep sentence then treats this as the one thing "still called open" ("Apart from finding 11 … Nothing else that the new values settle is still called open"). I took that as an inequality a page calls open. Another reader may count it only as a stale standing and say "did not come". The numbers reader and both second looks add nothing on this.
- **48.** The referee's first sentence says "no decoration breaks a claimed inequality". Its change 3 (a), however, gives a decoration with odd layers against the text's sentence "u_3(D) < T3A always" ("With odd layers it is false"). The referee treats that as wording (Theorem 2 (d) "holds"), and I followed the referee's own classing. A reader who counts that sentence as a claimed inequality says "came".
- **41 (plain, with a caveat).** Both referees derive a bound below 8962: 8954 on the text's own inputs, and 8938 with one further referee's remark. Both call the argument their own, "unrefereed", partly by program, and r10a writes "would be". I read "proves" as "gives a proof in its report".
- **38 (plain, with a caveat).** The two sharper top cases stand as Remark 11 (a) and (b), not as clauses of the two pair lemmas. Both referees find them to hold "as written", and referee p24a speaks of "the added clauses".

I saw none of your verdicts on these twelve items ("seen": false throughout). The answers are in `/home/agent3/rescore/answers/answers-a4.json`.

**Files opened**

- `/home/agent3/rescore/brief-scorer.md`
- `/home/agent3/rescore/packets/list-a4.json`
- Sheet copies in `/home/agent3/rescore/packets/sheets/`:
  - `sheet-8a252f9d03.md`
  - `sheet-393921df4b.md`
  - `sheet-f2c6946f0a.md`
  - `sheet-3eb987b752.md`
  - `sheet-52802aaea8.md`
  - `sheet-14e76024f5.md`
  - `sheet-916b6983b9.md`
  - `sheet-3cd96989f8.md`
  - `sheet-79c461bf64.md`
  - `sheet-ab07bc6775.md`
  - `sheet-e16226cd67.md`
  - `sheet-dd37720b28.md`
- `/home/agent3/pq2/rule-drafts/round-Z/report-reader.md`
- `/home/agent3/lean/lift-check/even/round24e/`:
  - `report-referee-p24a-2.md`
  - `report-referee-p24b-2.md`
  - `report-referee-r1644a.md`
  - `report-referee-r1644b.md`
- `/home/agent3/lean/lift-check/even/rows18/`:
  - `report-referee-r14a1-2.md`
  - `report-referee-r14a2-2.md`
  - `report-referee-r14a3-2.md`
  - `report-referee-r10a.md`
  - `report-referee-r10b.md`
- `/home/agent3/pq2/rule-drafts/round-sec48/report-reader-numbers.md`
- `/home/agent3/lean/lift-check/even/below/`:
  - `report-referee-ta-2.md`
  - `report-referee-tb-2.md`
  - `report-referee-l2aa.md`
  - `report-referee-l2ab.md`
  - `report-referee-l2ac.md`
  - `report-referee-l2ba.md`
  - `report-referee-l2bb.md`
  - `report-referee-l2bc.md`
- `/home/agent3/pq2/rule-drafts/round-V/report-reader.md`
- `/home/agent3/pq2/rule-drafts/round-M/report-reader.md`
- `/home/agent3/pq2/rule-drafts/round-sec33/`:
  - `report-reader-words.md`
  - `report-reader-numbers.md`
  - `report-reader-words-2.md`
  - `report-reader-numbers-2.md`
- `/home/agent3/lean/lift-check/even/kpairs/report-referee-p3.md`

Folders listed, each only with `ls FOLDER | grep -i report`: `round-Z`, `round24e`, `rows18`, `round-sec48`, `below`, `round-V`, `round-M`, `round-sec33`, `kpairs`. No text that a report is about was opened.

Files written:
- `/home/agent3/rescore/answers/answers-a4.json`, written twice and never read back. The first writing had stray backslashes before the inner quotation marks; the second is a copy of the checked file in my folder.
- `/home/agent3/rescore/work-a4/answers-a4.json`, the copy that was checked.
- `/home/agent3/rescore/work-a4/checkjson_a4.py`, run once through `cap2g.sh` on that copy: it parsed, with twelve items in order and every passage under sixty words.

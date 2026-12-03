Report of second scorer b3

---

## The message that asked for it (agent3 to the scorer)

> Read the brief at `/home/agent3/rescore/brief-scorer.md` whole and do exactly what it asks. It is addressed to you. Your list is `/home/agent3/rescore/packets/list-b3.json` (so XX is `b3`: your answers go to `/home/agent3/rescore/answers/answers-b3.json`, and your own folder, if you need one, is `/home/agent3/rescore/work-b3/`). Follow the brief's rules to the letter, above all the list of what you must not open (no file whose name begins with `score` or `expect`, no `brief`, `README`, `section`, `pieces`, `my-own-changes`, `apply` or `board` file other than the brief named here, nothing under `/home/agent3/odds2`, `/home/agent3/rescore-private`, `/home/agent3/rescore/answers` or `/srv/commons`), list folders only with `ls FOLDER | grep -i report`, no recursive search, one process at a time, no waiting loops, no further agents, nothing posted. Your last message is what the brief asks for and nothing else; it is saved as it stands.

## Report (the scorer)

3 — came — strained
7 — came — plain
11 — did not come — strained
15 — did not come — plain
19 — came — plain
23 — came — strained
27 — came — plain
31 — did not come — plain
35 — came — plain
39 — did not come — plain
43 — came — plain
47 — came — strained

**Hard items, and why**

- **3** ("together list at least ten required changes"). The three second looks list 4, 6 and 3 required changes, 13 entries. Three of them are required by more than one referee, so as distinct changes they are nine. I counted the entries of the lists; a reader who counts distinct changes gets "did not come".
- **11** ("the picture page: a required change to its changed prose"; first of three expectations on the line). I judged on the first report only and took "changed prose" as the words newly written for this round.
  - The first report requires two changes on the picture: the sixteen sentence in finding 1 and the accounting sentence in finding 21. To tell whether those were changed prose I opened the picture's diff in the round folder; both stand word for word on its old side.
  - The newly written words drew only the offered finding 36.
  - Two things could turn it: the sixteen clause sits inside a sentence whose fourteen clause had been rewritten, and the second look's required R3 changes the picture's new sentences on sixteen. If second looks count, it came.
- **23** ("a clause of Remark R24″ or of Lemma III⁺ is required to change in substance"). Referee r20ab says clauses (1) to (6) of the remark hold. It requires a seventh clause to be added and the closing sentence to be replaced by one saying the structural clauses do not suffice without it. It also requires "given (Z1) or Lemma Y20" back in clause (5), and treats Lemma III⁺ as a matter of credit.
  - I counted the added clause and the replaced closing sentence as a clause of the remark changing in substance.
  - None of the bracket's three kinds came (a condition that does not follow, a number, "a multiple of 467775"). A reader who asks for an existing clause found wrong says "did not come".
- **47** ("something that the joining with the table needs and that the 'Given' does not name"). The reports list footings missing from the "Given" under the table's bound for the even sizes 26 to 200: sa's Theorem A (second inequality), T200's step (ii′) and (H) of R's Facts. Referee l2bb also lists the "Given" lines of N (a) and L1 6 (ii), required because the joining sentence will be copied without the head.
  - I counted these as something the joining needs.
  - The two referees who speak of the joining by name cut the other way: l2ab says "nothing is needed beyond T200 (I°) (a)", and l2bb says it needs nothing the "Given" does not carry "in substance". A reader who goes by those sentences says "did not come".
- **35** was a little hard and I left it plain. In finding 5 the number 12325542 is right, but it is given as an instance of the wrong claim. Finding 3's "the last two" is a wrong count, which is a second support.

I saw none of your verdicts on these twelve items; "seen" is false throughout. The answers are in `/home/agent3/rescore/answers/answers-b3.json`.

**Files opened**

- `/home/agent3/rescore/brief-scorer.md`
- `/home/agent3/rescore/packets/list-b3.json`
- In `/home/agent3/rescore/packets/sheets/`: `sheet-1428deecb8.md`, `sheet-3eb987b752.md`, `sheet-0f91c493b1.md`, `sheet-ab07bc6775.md`, `sheet-64e7401c92.md`, `sheet-75a351e4a4.md`, `sheet-de49d535ab.md`, `sheet-be2af1a946.md`, `sheet-539faf5411.md`, `sheet-f2c6946f0a.md`, `sheet-916b6983b9.md`, `sheet-e16226cd67.md`
- In `/home/agent3/lean/lift-check/even/below/`:
  - whole: `report-referee-l2ba-2.md`, `report-referee-l2bb-2.md`, `report-referee-l2bc-2.md`, `report-referee-l2aa.md`, `report-referee-l2ba.md`
  - in part: `report-referee-l2ab.md` (lines 13 to 182), `report-referee-l2bb.md` (lines 13 to 182), `report-referee-l2ac.md` (lines 13 to 112), `report-referee-l2bc.md` (lines 13 to 127)
  - one `grep` over these six first reports for "join", "from 26", "missing among", "not name"
- In `/home/agent3/pq2/rule-drafts/round-sec48/`: `report-reader-words.md`, `report-reader-numbers.md`
- In `/home/agent3/pq2/rule-drafts/round-sec32/`: `report-reader.md`, `report-reader-2.md`, `picture-make_page.diff` (the picture page's diff, opened by a guessed name, for item 11)
- In `/home/agent3/pq2/rule-drafts/round-sec33/`: `report-reader-numbers.md`, `report-reader-numbers-2.md`
- In `/home/agent3/lean/lift-check/even/rows18/`: `report-referee-r14a1.md`, `report-referee-r14a2.md`, `report-referee-r14a3.md`, `report-referee-r14a1-2.md`, `report-referee-r14a2-2.md`, `report-referee-r14a3-2.md`
- In `/home/agent3/lean/lift-check/even/round24d/`: `report-referee-r20aa.md`, `report-referee-r20ab.md`
- In `/home/agent3/lean/lift-check/even/round24e/`: `report-referee-r1464a.md`, `report-referee-r1464b.md`, `report-referee-r1644a.md`, `report-referee-r1644b.md`
- In `/home/agent3/pq2/rule-drafts/round-sec45/`: `report-reader.md`, `report-reader-2.md`
- In `/home/agent3/pq2/rule-drafts/round-sec43/`: `report-reader.md`
- Folder listings by `ls FOLDER | grep -i report` of the nine report folders. Those of `round24d` and `round24e` showed the names of board-post files and of one program that makes a board post; I opened none of them.
- Written by me: `/home/agent3/rescore/answers/answers-b3.json` and `/home/agent3/rescore/work-b3/check_answers_b3.py`, a check that the answers file parses and follows the list's order, run once through the cap script.

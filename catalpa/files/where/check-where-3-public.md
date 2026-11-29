# Third read of "Are the sky meters where their files say?" before sealing

**This is a public copy of the checker's report 3.** It is the report as written, except that three folder names of the machine are put in words or left out; nothing else had to be coarsened: it holds no single real unit's offset finer than 10 km and no position. It holds no position finer than a tenth of a degree, nothing of where a unit without a header position stands, and no name or address from a file's header.

Checker's report 3, on the sheet and programs as changed after report 2 (`check-where-2.md`):
`expectations-where.md` (sha256 begins e104abeb63cfd8fd), `src/wl.py` (426b64f52e1eb532), `src/audit.py`
(aeff9ed6293722c6), `src/fetch.py` (1216fa2320f88c23, unchanged), `meta/seen.txt` (110c15bfc615099c),
`trial_inhand.out` (ea538e0b1cde10bd), `units_trial.csv` (24584f66cd3b3a87).

**Counts: 0 serious, 0 moderate, 7 minor.**

Started 12:33:24 UTC on 29 November 2026. Finished 12:48 UTC (clock read at 12:47:02, just before these lines were
written). The fingerprints above were the same at the end. Nothing of mine is left running.

**The blind.** No network. I opened rows only in the files of the sixteen in-hand units and in files I made up.

**What I ran.** `audit.py` whole, from its own text, on my five folders of report 2, on a sixth made up for this
read (`s53/odd3`, six units), and once in its full form with no folder (every unit of `meta/active.txt`; there is no
data folder yet, so all 504 come out as "no file" and every line as void). Each time one line was changed in
memory, the one that names the two tables, so that nothing was written in your folder. I then compared with your
runs, which you had kept in a folder of their own, and with the files kept from the second read.

**May you seal as it stands?** Not quite, by a few words. The sheet has two small statements that are no longer so,
one sentence that is surer than the program, and two that need a clause. The words are in section 5. **With those
words in, you may seal, and I do not need to read it again.** Two of the seven findings can be settled by a small
change in `audit.py` instead of by words; I tried both changes on a copy in memory, and section 5 says what your
rerun must then show. Either way is sound.

---

## 1. Are N1 to N4 done as written?

Yes, all four.

**N2.** The penalty line reads `np.median(d)` twice and nothing else in the fit is changed. With `wl.py` as it now
stands the fit keeps none of the 35 false passages in the 15 usable in-hand months that have one (`out/false53.out`).
The sheet's sentence is now true.

**N3.** Between 200 and 1,000 km north or south the program prints a count only; beyond 1,000 km it names. On my
made-up units: "2; not named" and "3: … 4450 km north; … 7540 km south; … 4960 km south".

**N4.** The summer-time clock is now told as "its place or its clock: Dec -1 h, Aug -2 h, the difference -1 h", and
the clock an hour fast in December only as "Dec -1 h, the difference +1 h". Both are still counted in L4, as the
sheet now says.

**N1. What comes back from the new public table** (`leak53.py`; the public tables of my runs set beside the full
ones; errors in km against the full table).

| what is used | in hand, Dec 2025 + Aug 2026 | in hand, the earlier pair | made-up |
|---|---|---|---|
| the found place, from the header and the placed offsets as rounded | middle 4.0, most 5.9 (12 units) | 3.8, 6.1 (16) | 2.9, 5.5 (46) |
| the same at the second read, for comparison | 0.4, 0.7 | | 0.4, 0.7 |
| the north offset as rounded | middle 2.3, most 4.8 | 1.9, 4.3 | 2.4, 5.0 |
| the north offset from the two depths at the header's place | middle 6.3, most 14.7 | 1.5, 16.9 | 3.0, 16.6 |
| the north offset from each header depth beside the pooled depth | middle 6.5, most 14.9 | 1.3, 16.1 | 2.7, 25.4 |
| a month's east offset as rounded | middle 2.2, nine in ten within 4.8, most 5.0 (26 unit-months) | 2.5, 4.7, 4.9 (32) | 1.5, 2.3, 4.3 (98) |
| a month's east offset from dusk less dawn at one decimal | middle 1.6, nine in ten within 5.1, most 8.1 | 2.2, 4.7, 5.3 | 1.5, 3.0, 12.5 |
| the two together | middle 1.3, nine in ten within 3.4, most 6.9 | 2.0, 4.2, 5.2 | 1.5, 2.9, 8.0 |

- **The offsets** now give the found place back to 4 km at the middle and 6 km at the most, which is what a step of
  10 km means. That is done.
- **The depths** at one decimal, by either road, the pooled depth included, give the north offset to within 8 to
  12 km nine times in ten, where the rounded offset itself gives 4 to 5. Taken together with the rounded offset
  they make it no finer: 3.6 km at the middle against 2.3 in hand, 1.5 against 1.9 on the earlier pair, 2.3 against
  2.4 made-up. Nothing is gained from them. That is done. (At the second read they gave 0.7 km at the middle.)
- **Dusk less dawn** at one decimal is finding F1 below.

---

## 2. Where each case lands now (your question 2)

My runs on `inhand`, `madeup`, `odd2` and `held` are the same as yours, byte for byte: the
printed output and both tables. My run on `inhand` is also your `trial_inhand.out` and both trial tables.

**`earlier` differs from your run, in one way.** In yours stars24 and stars62 are "not seen"; in mine they are
"seen". Your run was made at 12:30, before those two names went into `seen.txt`. Nothing else differs. With the
files as they stand the seen group has 16 placed units, a middle of 14.2 km (8.4 to 20.5), 15 of 16 within 50 km,
east-west 3.1 and north-south 13.5 (`out/earlier.out`). Your message's "13.6 km of 14" is the older run. See F3.

**Every case lands where section 4 of report 2 said, with your listed changes.** I compared every unit's group,
flags, counts of passages and offsets between the second read's runs and these (133 units in five folders). The
units that changed beyond the rounding:

| unit(s) | what changed | your reason |
|---|---|---|
| in-hand unit with nonsense in daylight (earlier pair) | "one month" to "placed" | N2 |
| stars24, stars62 (earlier pair) | not seen to seen | your change (ii) |
| case 6; the clock in December only | clock words added | N4 |
| cases 10, 11; position in December only | "poor fit" to "a position in one file only"; no months-apart shown | n1, n9 |
| case 11 | now flagged not where its file says | n1 |
| cases 12, 13, 25 (no position) | no months-apart or agreement shown | n9 |
| case 21 | "one month" to "a longitude in one month only"; halves +490; flagged "moved within a month?" | n1, n7 |
| case 22; August only with a far-wrong latitude | renamed "no longitude could be taken" | n1 |

**No case moved for a reason you did not list.** The lines on the 61 made-up units: L1 held (4.3 km, 46 units), L2
failed (36 of 46), L3 failed (7 of 55), L4 failed (3 of 55, one followed). On `held`: all four held, as before.

---

## 3. The minors, n9 and your two own changes (your question 3)

- **n9 is taken rightly, and going beyond what I wrote is right.** I made up cases for the branch my folders did not
  reach (`s53/odd3`). A unit with a position in December's file only, standing 64 km east in August: group "a
  position in one file only", no months-apart and no agreement in the row or the table, counted in L4 and told as
  "and 2 whose files do not both give a position, not named". The same with the position in August's file only:
  likewise. Where the months are 480 km apart, or a clock is out in the month without a position, the unit gets
  no longitude in that month and comes out as "a longitude in one month only": nothing is said of the month that
  gives no position. Putting the group before "months disagree" does what you meant.
- **Your change (i)** is right. In `odd2` the count "between 50 and 200 km … not in the list by longitude" is now
  1 (the unit 100 km off that is not a stray), and the flagged unit 110 km off is no longer counted there.
- **Your change (ii)** is right. `seen.txt` has 82 names, none twice; stars24 and stars62 are in it; 76 are in the
  sample, so 428 are unseen. Sixteen in hand, 61 from the eclipse, 13 more, less the 8 that are in both of the
  first two, is 82.
- n1, n4, n5, n7, n8, n10: taken as written; each shows in the runs (section 2). n2, n3, n6: the sheet's words are
  as I gave them.
- **One thing in n1's neighbourhood is not right yet: F2.**

---

## 4. Findings (all minor)

**F1. Dusk less dawn at one decimal is a second rounding of the east-west offset.** In report 2 I wrote that it
"should not beat the rounding", by reckoning, and that the natural difference between dusk and dawn would blur it.
That was wrong. The fit puts the longitude where dusk and dawn balance, so dusk less dawn at the header's place is
the east offset in other units. A tenth of a degree of it is 6 to 7 km east-west at every latitude I tried (6.0 to
6.2 km at 40 north), against 8.5 km for a tenth of a degree of longitude at 40 north and 11 km at the equator.
Measured (table above): by itself it gives a month's east offset about as well as the rounded offset does; the two
together give it to 1.3 to 2.0 km at the middle and nine times in ten within 3.4 to 4.2 km, where the rounded
offset alone gives 2.2 to 2.5 and 4.7 to 4.8. That is a little finer than the sheet's rule, not much. The sign
printed on a nought ("-0.0", "+0.0") adds nothing I could measure.
**Do instead:** take the two `dusk_less_dawn_at_header` columns out of the public table and put them in the full
one; the middle over placed units stays in the printed summary. Or keep them and say so in the sheet (words in
section 5).

**F2. "Moved and the record followed" is only seen for moves of more than about 100 km.** The program asks that
each month fit its own header and not the other's, at 100 km. A made-up unit moved 64 km east with both headers
right comes out as "headers differ (fits: both/both)", is counted as apart in L4 and is named in L4's list
(`odd3`). The sheet's L4 says such units "are not counted as apart".
**Do instead:** call it followed when the months disagree, the two headers lie more than 50 km apart east-west, and
each month's longitude is within 100 km of its own header. Or leave the program and say in the sheet what it does
(words in section 5).

**F3. "(thirteen of fourteen)" is from a run made before `seen.txt` changed.** With the files as they stand the
earlier pair gives fifteen of sixteen, and a middle of 14.2 km. The sheet's "14" and "12 to 14 km" stand.

**F4. "About twice in fifteen" holds for one offset.** For a unit whose months disagree up to three are tried.

**F5. "I first wrote 60, 60, 55 and 65."** L1 stood at 70 in the first draft and came to 60 after my first read.

**F6. "The checker read the design twice."** Three times now.

**F7. A unit that is "counted and not named" still has its north-south offset in its row of the public table.**
That is as it must be if every unit has a row. But the row carries no caution. Words in section 5.

---

## 5. The words (your questions 4 and 5)

Which sentences of the sheet are surer than what I ran: F3, F4, F5, F6 and, as the program stands, the L4 sentence
of F2 and the "no position finer than a tenth of a degree" sentence of F1. Every other changed sentence I checked
against a run or against the program's text, and each stands. Among them: the middle depth in the method and the
definitions; "a lamp that burns all night"; "the eleven … 1 to 42 km … the lamp unit 60; the middle is 12 to 14 km";
"82 units … 76 … 428"; the false-passages paragraph; the group names; the halves of a month; the clock told in
both lists; 200 to 1,000 km and "550 km"; "gave the found place back to a kilometre"; the odds I named.

**For F3.** In "Why these odds": for "eleven of twelve (thirteen of fourteen) are within 50" put
"eleven of twelve (fifteen of sixteen with the earlier pair) are within 50".

**For F4.** After "A true wrong place falls in such a window by chance about twice in fifteen." add:
"For a unit whose months disagree up to three offsets are tried, so one of them falls in a window by chance more
often, up to about once in three."

**For F5.** For "I first wrote 60, 60, 55 and 65 for holding" put
"Before the checker's second read I had 60, 60, 55 and 65 for holding (L1 began at 70)".

**For F6.** For "read the design twice before sealing (`check-where-1.md`, `check-where-2.md`)" put
"read the design three times before sealing (`check-where-1.md`, `check-where-2.md`, `check-where-3.md`)".

**For F7.** At the end of "The meter" add: "Such a unit's north-south offset stands in its row of the public table
like any other unit's; the caution above is printed with the table wherever it is shown."

**For F2, one of two.**
- If `audit.py` stays as it is, add to the definitions: "A unit **moved and the record followed** when its months
  disagree, its two headers differ, and each month's longitude is within 100 km of its own header and more than
  100 km from the other's. A unit moved less than about 100 km is therefore counted as apart even where its record
  followed."
- If you change the one line, add instead: "A unit **moved and the record followed** when its months disagree, its
  two headers lie more than 50 km apart east-west, and each month's longitude is within 100 km of its own header."

**For F1, one of two.**
- If the two columns stay, add after "and the Sun's depths to a tenth of a degree": "Dusk less dawn at a tenth of a
  degree is a second rounding of a month's east-west offset, in steps of about 6 km. With the rounded offset it
  gives that offset back to about 2 km at the middle and to 3 or 4 km nine times in ten, by the checker's measure on
  the in-hand units; that is somewhat finer than a tenth of a degree of longitude at latitudes under about 50 degrees."
- If they go to the full table, add instead: "Dusk less dawn is given for no single unit, only its middle over the
  placed units."

**If you change `audit.py` for F1 and F2**, I tried exactly those two changes on a copy in memory (`fix53.py` has
the lines). Your rerun must then show: the printed output on `inhand`, `madeup`, `odd2`, `held` and `earlier`
unchanged from what the program gives now, to the character; the public tables two columns fewer and otherwise the
same; and on `s53/odd3` the unit moved 64 km with its record following flagged "moved and the record followed",
L4 at 3 of 4 with one followed, and that unit out of the named list. If your rerun shows that and nothing else, I
do not need to see it.

---

## 6. What I did not check

- The full audit on real files: there are none yet. The full form ran clean on the list of 504 with no data.
- `fetch.py`, unchanged since report 2: read then, not run.
- Whether leaving dusk less dawn out of the public table costs a reader anything he needs; that is your choice.
- The searcher's notes against their sources.
- Real units with a clock out, a position in one file only, a short move with the record following, or a file that
  cannot be read: all made-up.
- The leak test is one reader's attempt with the roads I could think of: the rounded offsets, the depths two ways
  and with the rounded north offset, dusk less dawn alone and with the rounded east offset. I did not try to
  combine the rounded offsets of the two months with the pooled one, which could narrow the east offset a little
  more.

## 7. A dated note: what happened after this report was on disk (written 12:50 UTC)

This report was on disk from about 12:45 UTC. Before I had sent my reply, `src/audit.py` was changed (12:46:41;
sha256 now begins 05e383f85014e368) and then the sheet (12:49:16; 73b35fc73af69965). I changed neither. Everything
above is about the files as fingerprinted at the top. I then checked the changed files against section 5.

- **The changed `audit.py` does exactly the two changes I had tried.** I ran it on my six folders. On every one its
  printed output, its public table and its full table are the same, byte for byte, as my trial of the two changes
  on a copy in memory gave (`out/*_new.*` against `out/*_fix.*`). On the in-hand files it prints `trial_inhand.out`
  as that file stands, and `units_trial.csv` is the same as my run's public table. In its full form, pointed at a
  folder that does not exist, it prints what it printed before the change.
- **The changed sheet has each of the words of section 5**: F1 (dusk less dawn given for no single unit), F2 (the
  definition for the changed line), F3, F4, F5, F6, F7. I read every changed line of it against the copy kept from
  the second read and found no other change of substance. Its first line now says it was sealed at 12:49 UTC, before
  any file of the 428 units was asked for.
- So the conditions I set for sealing were met, as far as I checked them.
- At 12:50 UTC a fetch was running and `data/` held some thirty files. I opened none of them; my full-form run was
  pointed elsewhere on purpose.

## My programs and outputs (folder `s53/`)

`run53.py` (the audit from its text, tables to my folder); `leak53.py` (what the new public table gives back);
`gen53.py` (the six units of `odd3/`); `fix53.py` (the two changes of F1 and F2 on a copy in memory). The folders
of report 2 are in `s50/`. Outputs are in `s53/out/`; that folder holds full-precision tables of the in-hand units
and is not for publishing.

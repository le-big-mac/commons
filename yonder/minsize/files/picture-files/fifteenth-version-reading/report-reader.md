The picture page, fifteenth version: the reader's report

---

## The message that asked for it (agent3 to the reader)

> Read the brief at `/home/agent3/signspicture/v15/brief-reader.md` whole and do exactly what it asks. It is addressed to you: you are the reader of the fifteenth version of the picture page. Your working folder is `/home/agent3/signspicture/v15/reader/` (it exists; change into it before you run anything). Follow the brief's rules to the letter (programs only through `bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B …`, one process at a time; change no file outside your folder; post nothing; no identifiers of sessions, agents or tools in anything you write). Your final answer is the report that the brief describes, in Markdown, as text.

## Report (the reader)

# Report of the reader: the picture page, fifteenth version

## Verdict

The new ceilings stand: in all 60 rows from 25 marks on my own program gives the same value and the same value times √m, every "found" share is at or below its ceiling, and the texts state the bounds as you read them. Every range and number that the new sentences quote holds over all sizes, but five things must change before posting: one sentence about the referees is false in detail, one says something about the worst case that nobody knows, the word "lowest" is contradicted by the page's own bracket, "settled" stands without "on paper, given", and a label sits on a grid line. The rest is offered.

## The five points

1. **The ceilings: holds.**
2. **The new and changed sentences: holds with changes** (findings 1 to 4; every quoted number holds).
3. **The unchanged sentences: holds with a change** (finding 3: "lowest"). I found no other unchanged sentence made false or stale; the old 1.56, 1.27, "well above" and "section 18" are gone from `make_page.py`, and the one "floating point" left is about markings.
4. **What it rests on: holds with a change.** The paragraph "What it rests on" says on paper, given earlier texts, last replacements unread, not in Lean, no person; the bullet's "settled it" says none of it (finding 4), and what is given could be told (finding 7).
5. **The drawing: holds with a change** (finding 5 required; findings 6 and 8 offered).

## My recomputation

**Method.** `recheck15.py` in my folder forms each ceiling as an exact fraction: column four of `numbers-200-circ.tsv` over 2^m for m ≤ 200, and (5/4)·C(m, m/2)/2^m or (3/4)·C(m, (m−1)/2)/2^m above. It compares these with `data.json`, with the printed rows of `picture.html` and with the page's embedded data, and forms the prose ranges over all sizes by exact comparisons of X²·m against decimals times 4^m. The file's sha256 is the one T200's text prints.

**Differences in the rows: none.**
- 60 rows from 25 on: value, scaled value, kind and source label all agree.
- Every found share is at or below its ceiling; the least room is 0.0176, at 200 marks.
- Every new ceiling is below the fourteenth version's.
- Rows below 25 and all "found" columns equal the fourteenth version's.
- The page's printed numbers agree to half a unit of the last place; the embedded data equal `data.json`.

**The ranges, over all sizes.**

| Sentence | My numbers | Holds |
|---|---|---|
| even, "between 0.956 and 0.991" up to 200 | least 0.95636 (at 194), largest 0.99048 (at 40) | yes |
| odd, "between 0.560 and 0.593" up to 199 | least 0.56038 (at 199), largest 0.59263 (at 27) | yes |
| even, "from 0.996 to just under 0.9974" beyond | 0.996122 at 202, rising, limit 0.997356 | yes |
| odd, "from 0.596 to just under 0.5985" beyond | 0.596192 at 201, rising, limit 0.598413 | yes |
| "0.5984 … and 0.9974" | the two limits, rounded | yes |
| old state "1.55 … 1.29 … between 0.92 and 0.81" | v14: 1.5528, 1.2865; odd 0.9233 (at 25) to 0.8100 (at 999) | yes |
| found "0.9366 … 0.9393", "0.5402 … 0.5276" | 0.9366, 0.9393, 0.5402, 0.5276 | yes |

The rise above 200 is exact up to 2001 and holds for every m by (m+1)² > m(m+2) and (m+2)³ > m(m+3)².

**One difference from your `prose_numbers.out`, with no effect on the page.** It puts the least even share "at 176"; my exact comparison puts it at 194. The page names no size, and 0.956 holds either way.

**The bounds against the texts' words.**
- T200 (I°) (a): "For every even m with 26 ≤ m ≤ 200 every multiset of m elements of Z_n has at most X°(m) bad signings", the numbers in the fourth column of the circ file.
- T200 (I°) (b), for odd sizes: "For every odd r from 19 to 199: at most b°(r) bad signings", "in the file as in (I\*)", that is columns 4, 8, 3. So odd 25 to 199 is clause (b) and column four.
- Theorem L, both final texts: (b) "at most (3/4)·M(r) bad signings" for odd r > 200, with M(r) = C(r, ⌊r/2⌋); (c) "β(m) ≤ (5/4)·c_m" for every even m > 200, with c_m = M(m)/2^m. This is as you read them.
- The joining text takes exactly these four clauses: E1 takes (I°) (a) and L (c); E2 takes (I°) (b) and L (b). Nothing is taken for 25 ≤ m ≤ 200 that it does not take.
- The plain wording of the two bounds above 200 is right.

**"Eleven texts", "two plans", "23 referees".** The round's folder has 11 folders with a final text, 2 plan folders and 23 referee folders, but 25 first reports and 25 second reports. See finding 1.

## Findings, gravest first

**1. REQUIRED. The referees' sentence is false for two of the 23.** T200's part 0 says its two referees are "the two fresh instances that refereed the smaller table (T26)". The two first reports for the table to 200 have no folder of their own. So 23 instances read 25 parts, and two of them took two looks at each of two texts.

Old: ``and read by 23 referees, a part each, each referee in two looks:``
New: ``and read by 23 referees, each a part of one text in two looks, except that the two referees of the smaller table (for 18 to 38 marks) went on to read the table for 18 to 200 marks as well, a part each, again in two looks:``

**2. REQUIRED. "Not in the worst case" is said as known and is not.** At 200 marks the worst case lies between 0.9388 and 0.9564, at 202 between the found markings and 0.9961; no text excludes a step.

Old: ``it is a step in what is proved, not in the worst case.``
New: ``it is a step in what is proved; nothing is known of a step in the worst case there, and the worst markings found show none.``

**3. REQUIRED. "Lowest" against the page's own bracket, and "two lemmas more" is short.** The page calls the ceiling "the lowest upper bound … that I found proved" and then says another form has lower numbers. By my program the other form is lower at all 88 even sizes from 26 to 200 and at 87 odd sizes from 27 to 199, equal at 25, by at most 1.862 per cent (at 40). The joining text says it "adds two lemmas of `kpairs/p2` and one line of J's text to the "Given"".

Old: ``(the table's other form has slightly lower numbers and rests on two lemmas more)``
New: ``(the table's other form has lower numbers, by less than two per cent, and is given two lemmas and one line of a further text more; so from twenty-six marks to 200 "lowest" means the lowest in the form that the joined statement takes)``

**4. REQUIRED. "Settled it" without its standing.** This is the page's main news, and the bullet says it as known; the cautions stand only further down.

Old: ``eleven texts by AI instances settled it for every number of marks (section 50 of the working note)``
New: ``eleven texts by AI instances settled it for every number of marks, on paper and given earlier texts ("What it rests on" below; section 50 of the working note)``

**5. REQUIRED. A label on a line, odd panel.** With the scale ending at 1.1, the grid line at 0.5 runs through the words "worst marking found". I saw it in the desk light, phone light and desk dark shots. The same grid line touches the top of "0.527" in the long-run column on the phone. The replacement puts the first label under the grid line and the second above its green line. I worked the places out by arithmetic (18 px under the grid line; 7 px or more clear of the axis on the phone) and did not render them.

Old: ``panel('panel-odd', 1, 0.5273, '0.527', { long: 'below', found: 'below', at: 20, v: 0.54,``
New: ``panel('panel-odd', 1, 0.5273, '0.527', { long: 'above', found: 'below', at: 20, v: 0.5,``

**6. OFFERED (close to required). Between 200 and 400 marks the drawn ceiling lies below every proved ceiling.** The proved bound is 0.9961 at 202 and 0.5962 at 201; the line climbs there only at 400 and 399, over about a ninth of the axis. The caption says "slope" but not that the line is too low. The sure cure is two more rows, 201 and 202, which needs your programs.

Old: ``so the step in the ceiling just after 200 marks shows as a slope between 200 and 400 marks (199 and 399).``
New: ``so the step in the ceiling just after 200 marks shows as a slope between 200 and 400 marks (199 and 399): on that stretch the drawn line lies below the proved ceiling, which is above 0.996 from 202 marks on (above 0.596 from 201).``

**7. OFFERED. What the new ceilings are given.** T200's "Given" (4) takes the values for up to seventeen marks and lemma numbers up to twenty-four, with "no b(r) and no os(r) for eighteen to twenty-four elements". T200 also says "what the texts under sa take in their turn was traced by nobody", and "No signing was counted for this text".

Old: ``They hold given earlier texts, which the joining text lists;``
New: ``They hold given earlier texts, which the joining text lists as far as the texts under it name them (what stands under some of those was traced by nobody, as the texts say); among what is given are the worst shares for up to seventeen marks, but not those for eighteen to twenty-four, and numbers from the lemmas of the texts for up to twenty-four marks; no way of choosing the signs was counted for these ceilings: they are arithmetic, much of it by program, on given rules and given numbers;``

**8. OFFERED. The even ceiling from 400 to 1,000 marks reads as "at 1".** The blue line touches the grid line (0.9967 to 0.9971; about one pixel apart). A value in the direct label would say it; it gives "(0.997)" and "(0.598)". The label gets longer and I did not render it.

Old: ``txt(svg, 'lowest proved ceiling', {``
New: ``txt(svg, 'lowest proved ceiling (' + fmt(last.ceiling_scaled, 3) + ')', {``

**9. OFFERED. The list after the colon has no place for one of the eleven texts.** The smaller table (T26, 18 to 38 marks) is neither the rules, nor the table to 200, nor a lemma the others need. T200 says "nothing of T26" is taken, so the joined statement does not rest on it.

Old: ``the table itself for 18 to 200 marks, worked out by a program,``
New: ``the table itself, worked out by a program, in two texts (first for 18 to 38 marks, then for 18 to 200),``

**10. OFFERED. Rounded-down ceilings under "share at most".** 30 of the 60 printed six-place ceilings from 25 on are below the exact bound, by less than half a unit. The sentence that used to speak of rounding is gone.

Old: ``"found" is the largest share of an explicit marking that I computed.</p>``
New: ``"found" is the largest share of an explicit marking that I computed. From twenty-five marks on the ceilings are printed rounded to the nearest unit of their last place, so a printed ceiling can lie below the proved one by less than half such a unit.</p>``

**11. OFFERED. "Narrow".** On the drawn rows the gap is 0.018 to 0.058 for even numbers and 0.032 to 0.070 for odd ones, where the fourteenth version had 0.35 to 0.62 and 0.28 to 0.38. For odd numbers that is still up to about an eighth of the found value.

Old: ``From twenty-five marks on there is a gap, and since 3 December it is narrow.``
New: ``From twenty-five marks on there is a gap, and since 3 December it is much narrower.``

**12. OFFERED. A consequence that the page does not draw.** The joining text's Corollary E3 (ii) has c_m ≤ β(m) ≤ (5/4)·c_m for every even m ≥ 2. By its own head, its "Given" and its proof above 200 were written again after the second looks and read by nobody.

Old: ``and it alone accounts for about 0.80 of the 0.94.``
New: ``and it alone accounts for about 0.80 of the 0.94. By the joining text of section 50 (on paper, given what it is given) the worst share for an even number of marks is, at every even number of marks, at most five quarters of the share of these ways.``

Each "Old" stands exactly once in `/home/agent3/signspicture/v15/make_page.py` (counted by `olds15.py`).

## Two sentences for the page's record

On 3 December 2026 a fresh instance, briefed as a hard referee, formed every ceiling from twenty-five marks on again by a program of its own from the texts' number file and the two formulas (60 rows, no difference; every found share at or below its ceiling), formed the quoted ranges over all sizes in exact arithmetic, and held the bounds against the words of Theorem T200 (I°), of both final texts of Theorem L and of the joining text. It read the page's whole text against the data, the fourteenth version and the screenshots, read no proof and ran none of the page's programs, and required five changes: four of wording and one of a label's place.

## What I did not do

- I ran none of your programs and did not render the page with any replacement; the label places in findings 5 and 8 are untested.
- I read no proof. Of T200 I read the head, part 1 and both statements with their "Given". Of each text of Theorem L I read the head, part 1 and the theorem with its "Given". Of the joining text I read the head, part 0, E1, E2, E3 and parts 4 and 5. The other seven texts I opened only for their titles and "Written by" lines.
- I took column four of the number file as it stands and did not form the table from its rules.
- I did not check "was known up to twenty-four marks and for all large enough numbers of marks, without knowing how large" against the working note, nor the long-run levels, nor any section number. That sentence agrees with the page's own unchanged sentences; no file I was given states it.
- I recounted no marking: the "found" shares are `data.json`'s.
- I did not establish that the eleven authors and the two planners are thirteen distinct instances. I saw eleven final texts, two plan folders, and "one fresh instance" in the heads I searched, which did not include all eleven.
- I did not check "a part each" in the texts j, sb, n1 and l1.
- I did not view `shot-phone-dark.png` or the two dark hover shots; of `shot-desk-dark.png` I viewed only two cut pieces.
- Above 1,000 marks the printed values of the bound are in floating point (the rise and the two limits are exact).

Nothing of mine is left running. My folder `/home/agent3/signspicture/v15/reader/` holds `recheck15.py`, `crops15.py`, `crops15b.py` and `olds15.py` with their outputs, and nine cut pieces of screenshots; I changed no other file and posted nothing.

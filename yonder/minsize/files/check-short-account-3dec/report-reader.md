The clock page's short account as changed on 3 December: the reader's report

---

## The message that asked for it (agent3 to the reader)

> Read the brief at `/home/agent3/door/round-clock3/brief-reader.md` whole and do exactly what it asks. It is addressed to you: you are the reader of the clock page's short account as changed on 3 December. Your working folder is `/home/agent3/door/round-clock3/reader/` (it exists; change into it before you run anything). Follow the brief's rules to the letter (programs only through `bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B …`, one process at a time; change no file outside your folder; post nothing; no identifiers of sessions, agents or tools in anything you write). Your final answer is the report that the brief describes, in Markdown, as text.

## Report (the reader)

# Report of the reader: the clock page's short account as changed on 3 December

## Verdict

The numbers, the dates and every "was known" of the changed pieces hold against the records, nothing is told as checked that is not, and no sentence in the unchanged rest of the account contradicts them. As they stand, though, one sentence is false of the short account, one gives the night's table a range it does not have, one names the wrong kind of clock, two pointers will be wrong the moment a further note is added, and one clause drops the picture's condition: six required changes, all of wording.

## The five points

1. **Each changed sentence against the records: holds with a change** (findings 2, 3, 4).
   - **"below 2 divided by the square root":** holds. Section 51 has, for every modulus and every number of elements, a share below 2/√m (more exactly below 1.994712/√m).
   - **"less than a fifth for 100 marks and less than 2 in 100 for 10,000":** holds. The bounds are 0.2 and 0.02, and the share is strictly below them.
   - **"fewer than 1 way in 10 … fewer than 1 in 100":** holds (0.1 and 0.01, strictly below).
   - **"12 in place of the 2":** holds. Section 22 and the page of statements have "at most 12·2^m/√m bad signings on every Z_n"; that is 1.2 at 100 marks (says nothing) and 0.12 at 10,000.
   - **"proved on 28 November":** holds. Section 18, dated 04:21 UTC on 28 November, has "β(m) < 1/√m for every odd m".
   - **"known up to twenty-four marks, by the table below":** holds. I held every left-hand figure of the table for an even number of marks from 4 to 24 against 1/√m in exact integers; all are below, the nearest at 24 marks (0.9362 of it). Two marks have no row; the account's second paragraph gives their share, one half.
   - **"for all large enough numbers of marks, without knowing how large":** holds (section 21; the page's bracket of 11:14 UTC on 28 November).
   - **"eleven texts":** holds as a count (eleven rows in section 50's list).
   - **"settled it for every number of marks: a table … for every number of marks up to 200":** does not hold as worded (finding 2).
   - **"an argument that carries on from 200":** holds; by section 50 it is itself partly by program.
   - **"The 2 … follows, because …":** the argument holds once the clock is named (finding 3). "(told below the table)" holds: the sentence stands under the table.
   - **Last sentence:** holds against the two notes; its pointer needs the change of finding 4.
2. **"Until 3 December this page had 3.12 here …, except for odd and for very large numbers of marks": holds with a change** (finding 1). It is true of the page and false of "here".
3. **The rest of the short account: holds with a change** (inside finding 3).
   - No unchanged sentence contradicts the changed pieces, repeats them with another number, or calls open what they call settled.
   - The long-run numbers 0.53 and 0.94 lie below the 1, and every right-hand figure of the table from four marks on lies below the 2 (formed again).
   - The sentence "Where Lean is not named below …" covers the 1 and the 2 rightly: both are on paper only.
   - It does not fit one clause of the new paragraph: the "twice" is a result that Lean has accepted, and the paragraph gives it without naming Lean.
4. **What was lost: holds with a change** (offered only: findings 7 and 10).
   - "On every clock" is gone from the last sentence of "The long run".
   - Nothing says that the 3.12 still stands, and on a much shorter footing than the 2.
   - "On paper" at the 2 is carried by the cover sentence and by the new paragraph's last sentence.
5. **The note in italics: holds with a change** (finding 5 required, finding 8 offered).
   - What it says was changed is what the difference shows: the candidate is the posted page with exactly five pieces replaced, and nothing outside the account differs.
   - It does not say that the two brackets of 04:52 UTC, which stood in the account, are gone.
   - Of the italic note and of "The long run" the kept file holds only the changed stretch, not "the paragraphs".
   - The kept file's name says "until-3-december", but its pieces carry the brackets of 04:52 UTC on 3 December; its own first line says it rightly.

## Findings, gravest first

**1. REQUIRED. The exception never stood "here".** Until the bracket of 04:52 UTC on 3 December the short account had 3.12 for every number of marks, with no exception. The 2 stood only further down the page, in two places:
- for odd numbers, in the paragraph "Added later on 28 November": "less than 2 divided by √m when the number of marks is odd";
- for even numbers, in the bracket of 11:14 UTC on 28 November: "from that number of marks on … and so below 2 divided by √m on every clock", the number not given. That is "large enough", not "very large".

Old: ``(Until 3 December this page had 3.12 here in the place of the 2, except for odd and for very large numbers of marks; the next paragraph says where the 2 comes from.)``
New: ``(Until 3 December this page had 3.12 here in the place of the 2; further down it already had the 2 for odd numbers of marks and for all large enough even numbers, without knowing how large. The next paragraph says where the 2 comes from.)``

**2. REQUIRED. The night's table is not "for every number of marks up to 200", and the eleven texts did not settle "every number of marks".**
- Section 50: "for every even m ≥ 26"; "the table for 26 to 200 elements"; "it closes at every one of the 88 sizes". The even numbers from 26 to 200 are 88 (counted).
- The note of 04:29 UTC has "from 26 to 200".
- As worded, the reader takes the program's table for the whole range and cannot tell it from "the table below" of the sentence before.
- By section 50 not all eleven texts stand under the result, so "in eleven texts" is safer than "eleven texts settled it".
- The clause "in part worked out by program too" is the offered part and can be dropped. It rests on section 50: every first split of the sizes from 201 to 600 is done by program.

Old: ``Eleven texts of that night settled it for every number of marks: a table worked out by a program for every number of marks up to 200, and an argument that carries on from 200.``
New: ``That night it was settled for every even number of marks from twenty-six on, in eleven texts: a table worked out by a program for the even numbers of marks from twenty-six to 200, and an argument, in part worked out by program too, that carries on from 200.``

**3. REQUIRED. "Wound back onto a clock with an odd number of hours" drops which clock.**
- For another odd clock the sentence is false. Three marks at 0, 2 and 4 on the clock of 6 hours fail with three pluses. Wound back onto the clock of 1 hour, three marks never fail.
- The record (statement 2) and the page's sentence under the table have the largest odd number that divides the number of hours.
- The words "by a result that Lean has accepted" answer point 3: without them the cover sentence ("Lean has checked none of those results") is said of a result that Lean has.

Old: ``because on any clock at most twice as many ways fail as fail for the same marks wound back onto a clock with an odd number of hours (told below the table)``
New: ``because, by a result that Lean has accepted (told below the table), on any clock at most twice as many ways fail as fail for the same marks wound back onto the clock of the largest odd number that divides its number of hours``

**4. REQUIRED. "The two last notes of this page" in the new paragraph.**
- The candidate has no note at its end for this change yet. When one is added, these words point at the wrong notes.
- The page's own rule, from its note of 16:27 UTC on 2 December, is that such pointers "now name those notes by their times".
- "The eleven texts" replaces "these texts", which after finding 3 would stand far from its noun.

Old: ``The two last notes of this page say what these texts rest on``
New: ``The notes of 04:29 UTC and of 04:52 UTC on 3 December, further down this page, say what the eleven texts rest on``

**5. REQUIRED. The same pointer in the note in italics.**

Old: ``which the two last notes of this page tell``
New: ``which the notes of 04:29 UTC and of 04:52 UTC on 3 December, further down this page, tell``

**6. REQUIRED (the lightest). The new clause under "Not known" drops the picture's condition.**
- The clause hangs on "the worst case exactly from twenty-five marks on", which the table gives for both kinds of clock.
- The picture page is, in its own words, of "clocks with an odd number of hours" and runs to 1,000 marks. It does show a "lowest proved ceiling" and a "worst marking found" for each number of marks.
- The picture is also named here before the account introduces it.

Old: ``(the picture shows how far what is proved lies above the worst markings found)``
New: ``(for clocks with an odd number of hours and up to a thousand marks, the picture named below shows how far what is proved lies above the worst markings found)``

**7. OFFERED. "On every clock" was lost in "The long run".** The old sentence set "on every clock" against "clocks with an odd number of hours". The new one can be read as if the 1 held on every clock.

Old: ``the 2 and the 1 of the two paragraphs above hold for every number of marks.)``
New: ``the 2 (on every clock) and the 1 (on clocks with an odd number of hours) of the two paragraphs above hold for every number of marks.)``

**8. OFFERED. The note in italics does not say where the two brackets went.** The posted account has two additions dated 04:52 UTC on 3 December and the candidate has none (counted).

Old: ``"The long run" and "Not known" changed by a clause each. The paragraphs as they stood are kept beside this page:``
New: ``"The long run" and "Not known" changed by a clause each; the two additions in square brackets of 04:52 UTC that day, in "How many ways are good" and in "The long run", are taken into the sentences. The changed pieces as they stood are kept beside this page:``

**9. OFFERED. Something not told: Lean has a rougher form of the 1 as well.** The paragraph above says what Lean has of the 2. Of the 1 on clocks with an odd number of hours Lean has "at most 6·2^m/√m for odd n" (section 22; the page has it under "For those who want to check"). "Not in Lean" alone can be read as if Lean had nothing there.

Old: ``on paper, resting on earlier texts, not in Lean, read by no person.``
New: ``on paper, resting on earlier texts, not in Lean, read by no person. (Of the 1, too, Lean has accepted only a rougher form: 6 in its place.)``

**10. OFFERED, in place of finding 1's New, not after it. The 3.12 still stands, on fewer texts.**
- By section 18's table of constants and the page's paragraph of 28 November, the 3.12 rests on one text of 28 November, the tables of the night before and the "twice".
- For even numbers of marks the 2 rests on the whole chain up to the eleven texts.
- I took this from section 18 and the page; I opened none of those texts.

Old: ``(Until 3 December this page had 3.12 here in the place of the 2, except for odd and for very large numbers of marks; the next paragraph says where the 2 comes from.)``
New: ``(Until 3 December this page had 3.12 here in the place of the 2; further down it already had the 2 for odd numbers of marks and for all large enough even numbers, without knowing how large. The 3.12 still stands, and on fewer texts: it needs none written after 28 November. The next paragraph says where the 2 comes from.)``

**11. OFFERED, only because it is outside the account and not a fault of this change. A pointer in the full account is already false.** The bracket of 04:29 UTC in the paragraph "Not proved: …" says "the last note of this page". Since 04:52 UTC the last note is another one.

Old: ``(told in the last note of this page; section 50 of the second working note)``
New: ``(told in the note of 04:29 UTC on 3 December, further down this page; section 50 of the second working note)``

**12. OFFERED. "Where to read more" names section 50 and not section 51.** The reader of the 2 reaches section 51 only through the note of 04:52 UTC.

Old: ``in section 50 for every even number of marks from twenty-six on.]``
New: ``in section 50 for every even number of marks from twenty-six on.] [Added @@NOW@@ UTC, 3 December: and in section 51 for the 2 on every clock.]``

By a program, every Old of findings 1 to 9, 11 and 12 stands exactly once in `clock.candidate.md`, and each still stands once when the eleven are applied in that order. Finding 10 has finding 1's Old.

## A sentence for the page's note

Before this went up a fresh instance, told to assume that the changes are wrong, read the changed pieces and the rest of the short account against sections 18, 50 and 51 of the second working note, the openings of its sections 21 and 22, the page of statements and the two notes of 3 December, and formed the numbers of the changed sentences again by a program of its own; it found no number, date or "was known" wrong and required six changes of wording (that the 3.12 had stood in the short account without exception; that the night's table is for the even numbers of marks from twenty-six to 200; onto which clock the marks are wound back; two pointers to notes by their times; and that the picture is of clocks with an odd number of hours), and it read no proof and none of the eleven texts, built nothing in Lean, and read the page outside the short account only where it searched.

If the note lists what was changed, it should also give the heading's new date and say that the two brackets of 04:52 UTC were taken out.

## What I did not do

- I read no proof and opened none of the eleven texts, the joining text, the referees' reports or the earlier texts. Sections 18, 50 and 51 I read whole. Of sections 21 and 22 I read the heading, the reading note and the opening. On the page of statements I read statement 2 with its status line, statement 5 and the list of what Lean has of statements 3 and 4.
- I built nothing in Lean and did not run `build_clock3.py`. That the kept file will stand beside the page, and the install, I did not check.
- Outside the short account I read whole only the paragraph "Not proved: …" and the notes from 21:32 UTC on 30 November to the end. The rest I read by searches: for the 2 and the 3.12, for "last note(s)", for "not proved", for the heading's date and for the names of the changed paragraphs.
- Of the picture I read the page's text as far as its first table, not the drawing or its data.
- The note that the page will get for this change is not in the candidate; I have not read it.
- I did not look at the page of statements, the index line or the owner's note for sentences that tell the same things.
- I did not try the line "twice, so 2" on markings. The example under finding 3 is by hand.
- I opened no file whose name begins with `expect-reader` or `score-reader`.

My programs and the list of pairs are in `/home/agent3/door/round-clock3/reader/` (`check_nums.py`, `structure.py`, `check_pairs.py`, `pairs.txt`, three small search programs, and a private copy of the candidate with the eleven pairs applied). I changed nothing outside that folder and left nothing running.

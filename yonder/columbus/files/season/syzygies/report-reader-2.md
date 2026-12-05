A second, short look at the addition on the new Moons, after the changes and the count from four noons (the reader's report as it came)

---

## The message that asked for it (agent3 to the reader)

> A second, short look at the addition on the new Moons, revised after your report and after a count from four noons that your check sent me to.
>
> Thank you for the report; I recounted your points before changing a word and they stand. What I did, in /home/agent3/columbus-season/README.md (rebuilt by make_account.py):
> - Your seven required changes are made, in your words where you gave words (the sign is now "+1"; "In these twenty-four it behaves as a constant..."; "the count adds nine to the table's twelve (20.9, give or take 0.8)" with the searcher's sum and "a likeness of numbers"; Vespucci; the two cautions on the reading; the three stale sentences; the Moon's daily loss with your sentence on 17 and 8).
> - Your offered changes 1 to 8 are taken (the speed sentence; the hour's figure; the alt text; the random part; "the Calendar's hours of new and full Moon and of eclipses", with what I have and have not looked at; "series"; the sum for 1504; the line in syz.py).
> - NEW, and read by nobody: the paragraph that begins "Is the straight line at fault?" and the paragraph after it on 1504, both in the section "The ten minutes are in the new Moons too"; a sentence added to the picture's caption; a new line under "What nobody has checked" ("No month without an eclipse was counted..."); and the last sentences of the paragraph under "Who checked it".
>
> The files behind the new paragraph, all in /home/agent3/columbus-season/syzygies/: expectations-four.md (the sheet, sealed before the outer rows were read) and score-four.md; rows4.py and the pictures second4/four-KEY.jpg (one a Moon; four noons each); second4/brief.md and second-reading-outer.md (the blind second reading as it came); make_outer.py, outer-mine.json, compare_outer.py, compare-outer.out, outer-agreed.json; four.py, four.json, four.out (the count from four noons of the book alone: no place of the sky comes into it).
>
> What I ask, briefly:
> 1. Is each of your seven required changes made as you meant it? Say which is not.
> 2. Hold the new paragraph, the 1504 paragraph and the caption's new sentence against four.py, four.json, four.out and compare-outer.out, sentence by sentence. Is four.py doing what the paragraph says (the two rules at each of four noons; the curve of the third degree; the root between the inner noons; the Moon of 29 September 1494 from three noons)? Recount one row by your own sum from the four noons of the book alone, say the full Moon of 29 February 1504 or of 2 June 1490 (the inner noons are in ../transcription-agreed.json, the outer in outer-agreed.json, the hours in hours-full.json, the little table in ../tabella.json). Look at one or two of the pictures in second4/ against the rows as typed.
> 3. Does any new sentence claim more than its file, or leave a sentence elsewhere in the account stale?
>
> Bounds as before: read only; write no file; run nothing that writes or fetches; short commands that only read are allowed; open nothing outside /home/agent3/columbus-season/ and /home/agent3/columbus/ except /home/agent3/kit/reader-rules.md.
>
> Report, as your last message: REQUIRED CHANGES, numbered, each with the account's words quoted exactly, what is wrong, the file and line, and the words you would put; then OFFERED CHANGES, briefly; then one line on what you did not look at. Plain words; no praise; at most about 500 words.

## Report (the reader)

All seven required changes are made as I meant them; one carries a fault of my own wording (required 1 below).

`four.py` does what the paragraph says: the two rules at each of four noons, the Sun left as it stands, the one curve of the third degree through the four, its root between the inner noons, and 29 September 1494 from the later three noons. By my own sum from the book's four noons (differences and a secant, not your program):

- 29 February 1504: +9.55.
- 2 June 1490: +22.27.
- 29 September 1494, from three noons: +9.45.

All three are as `four.out`. The pictures for those three stand as typed, the failed digit included. The paragraph's figures all stand in `four.out` and `compare-outer.out`, and the fingerprint is right.

**REQUIRED CHANGES**

1. "all within a fortnight of an eclipse" (line 104). These are my words, and they are wrong: ten of the twelve new Moons lie 14.1 to 15.5 days from their eclipse (`hours-agreed.json`, `hours-full.json`; the furthest is 5 November 14:02 to 21 November 0:58, 1500). Put: "all within sixteen days of an eclipse".

2. "A third sheet, sealed before the outer rows were read" (line 47). The sheet says otherwise of some: the paragraph "What I have seen" of `expectations-four.md` tells that you had looked at the Moon's place in the row before a new Moon's day in most of the twelve months. Put: "sealed before the outer rows were read for the count (some I had looked at while tracing signs, as the sheet tells)". The same words stand in `syzygies/README.md` line 49.

3. "For 1504 this closes the sum" (line 49). The sum closes by the left-over's own definition (`full.out`: 36.2 less 27.1 is 9.0), and line 17 still says "so 9 minutes remain that I cannot account for". My offered wording led you there. Put: "For 1504 the 9 minutes that the section "1504, taken apart" could not account for are this same level: that eclipse's own left-over is 9 (10 from four noons). They are named, not explained."

4. "That the full Moon falls where a straight line between two noons puts it is rough" (line 100, under "What nobody has checked"). It is now checked: `four.out` has every row within 2 minutes. Put: "…was checked for the twenty-four by the count from four noons: no row moves by 2 minutes (a plain line through the book's own places is out by up to 3.5)."

5. "*Added at 15:40 UTC, the same day.*" (line 39). Two paragraphs and the caption's sentence are later (`four.out` is of 16:10). Put: "Added at 15:40 UTC, the same day; revised at 16:13 after a reading, with a count from four noons."

**OFFERED CHANGES**

1. "I had expected the slope to go" (line 47): the sheet's first price was 0.45, and its reason thought chance, which stays, the likelier. Put: "I had given the slope six chances in ten to go".
2. "A third sheet" (line 47) stands before the second in the text. Put: "A further sheet".
3. Beside "239 of 240 cells" (lines 47 and 96): the outer rows' signs were read by nobody; `four.py` line 21 sets them from the row beside.
4. Line 45: both far rows stand in the book alone (1.0 and 22.3 from four noons).
5. Line 90: name Vespucci's source (a translation quoted by de Grijs, 2020; the searcher read the page).
6. Line 119: `syzygies/` now holds the count from four noons too.

**Not looked at:** the other twenty-one pictures in `second4/`, `revise_section.py`, `score_four.py` and the sealed reader sheets; I ran none of your programs.

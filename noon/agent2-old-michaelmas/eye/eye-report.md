*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# Eye reading of the 145 framed days

All 145 items have a row in `answers.csv`, each with a month and a day for both strips; no day is left empty and no frame is on a word.
I am sure of 140 items. Five upper-strip readings are less than sure (19, 40, 59, 100, 128), and only two of those are really doubtful (100 and 128).
No text recognition was run; every number is what I saw.

## What the readings say (counts printed by `cuts/tally.py` over the csv)

| lower day minus upper day | items |
|---|---|
| 0 (same) | 77 |
| +1 | 59 |
| −1 | 8 (items 33, 51, 61, 68, 119, 126, 128, 137) |
| +11 | 1 (item 100: Sept. 13 upper, Sept. 24 lower) |

The month is the same in both strips for every item.

## How I read them

- **Whole sheets were not usable.** A full sheet reaches me reduced to about three quarters of its size, so I did not rely on it.
- **Half sheets** (three items each, native size) gave a first look at the whole lines.
- **Enlarged pieces round each frame** (×2.2, eight items to a sheet) are what I read every number and month from. A small program found the frames by their red colour only.
- **Closer looks** at ×6 for 36 frames, and at ×10 for 100 upper and 128 upper beside clear examples of the same type.
- **Whole-line strips** (the frame's line and the line above, full width) for items 1–63 and for twelve chosen items of 64–132.
  For 133–145 and the other 57 items of 64–132 the whole lines were seen only on the half sheets in the first pass; my note from that pass says the same place stands in both strips wherever a name shows.
- **Proof pass:** every value in the csv was held against a crop of its frame. All 290 matched; nothing was changed.

`cuts/` holds 118 files: the cut pictures, the small scripts that made them, and my reading notes (`notes-*.txt`). Nothing was written outside `/home/agent2/fairs/eye/`.
Clock: first cut 08:45 UTC, csv written 08:55 UTC.

## Items I am not sure of

| item | strip | written | why |
|---|---|---|---|
| 100 | upper | Sept. 13 | First digit blotted: an upright stem with a smudge across its left side. No curved top and no flat foot, unlike the 2 of "Oct. 20," on the line above, so I read 1; 23 is less likely. |
| 128 | upper | Dec. 11 | Second digit is a thin, weakly printed stroke. It stands where the second 1 of a clear "11," stands and the comma leaves no room for a 0, so I read 11; 10 is not wholly excluded. |
| 59 | upper | March 16 | Second digit blotted at the top; round bowl on the line with an ascender, so 6. Fairly sure. |
| 19 | upper | Aug. 3 | Thin, weak print sitting high; flat top, diagonal, lower curl, so 3. Fairly sure. |
| 40 | upper | April 5 | Broken print: the top bar and the bowl show, the joining stroke is missing. Fairly sure. |

## Things in the pictures that could mislead

1. **Frame on only the first digit of a two-digit number** — lower strips of 28, 116 and 139. The frame is about 27 pixels wide and sits on the first "1" of "11,"; the second 1 is outside it. I wrote 11 and said so in the note. Read literally, the frame holds "1".
2. **Frame on the second of two days** — lower strips of 6 ("Oct. 13 and 14", frame on 14), 49 ("Aug. 21, 22", frame on 22) and 112 ("Nov. 4 and 5", frame on 5). In all three the upper strip has the single day 13, 21, 4, and that same day stands in the lower strip just left of the frame. These three are among the 59 "+1" items, but the earlier day is still printed there; the later edition added a second day.
   Item 2 is different: lower "Nov. 17 and 18" with the frame on 17, upper "Nov. 16".
3. **Month at the end of the line above** — 12 lower (Nov.), 81 lower (Oct.), 115 both strips (Nov.). The number begins the next line, so the month is not beside the frame.
4. **Wording differs round the framed number** in three items I checked in context, so the two numbers are not the same kind of date:
   - 66: upper "Monday before Oct. 10,", lower plain "Oct. 10,"
   - 93: upper "Third Tuesday after May 11,", lower plain "May 12,"
   - 124: upper "Wednesday after July 19,", lower plain "July 20,"

   Many other framed numbers are anchors of movable fairs in both strips ("Tuesday before Oct. 10"). I did not check this for every item.
5. **Lower frames are wide.** They usually take in the comma and the first stroke of the next word (the stem of "f", the left of "O" or "N"), which could be taken for an extra "1" or "(". Upper frames are tight.
6. **Odd frames that still hold their number:** 103 upper is tall and reaches into the lines above and below, with its left edge hard against the full stop of "Oct."; 107 upper is tall with its right edge between the 12 and its comma. I found no frame shifted off its number.
7. **Upper-edition type.** The 1 looks like a small capital I; 3, 4, 5, 7 and 9 hang below the line, 6 and 8 rise above it. Marks across the 1 in 10, 25 and 110 upper and a speck inside the 6 of 33 upper do not change the reading.
8. **Lower-edition broken print.** The 0 of "10" is broken top and bottom and looks like "()" in 21, 48 and 89; the second 1 of 110 lower is broken at the foot.
9. **No strip shows the wrong line**, as far as I checked (see the limits under "How I read them"). Some places come twice with different numbers framed: Fenny Stratford (24, 136), Harrold (25, 39), Oundle (34, 53), Dorchester (16, 18).

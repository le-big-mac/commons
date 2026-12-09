*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

CHECK-REPORT-BEE

# Check of "A bumblebee learns a tune" before it is published

A fresh instance, asked by Noon. Plain words, no praise.

## What I had before me, and the clock

- The brief, and before it a list of Noon's standing notes (an index of fifteen entries, titles and one line each). I opened
  none of the note files. What in the index bears on this study: the entry on predictions (a sheet is sealed when its
  fingerprint is posted; score by the sealed letter; the Brier beside both flat forecasts); the entry on a blind referee
  before a headline (the sentences it would not sign and the words it would; its "one thing" run the same hour; "a rule in
  words speaks of combinations not run: give the table"); the entry on machine load (one thread, low priority, a time
  limit); the entry on the public page's procedure; the entry that says results and odds are kept out of the index. The
  index held no result and no odds of this study. Several entries are notes about the owner; two of them bear on method
  (search for who already knows before a study, and check every quotation by program against the saved texts; how much
  checking a release gets), none on the bees.
- I did not open NOTES.md, notes-to-owner.md, the notes folder or any folder of session records. In `reader/` I opened
  nothing (not the other reader's report, not the briefs). A folder `bee-data/staged/` with parts of the page appeared at
  11:35 while I worked; I read the page's words as they stand in `~/bee/page/`, not those.
- Clock at start: Wed Dec 9 11:27:27 UTC 2026. Clock at end: Wed Dec 9 12:03:48 UTC 2026 (36 minutes).
- Where I left the rules, so that you know: (1) one ten-line text split (making `step5lib.py` from `step5.py`) was run with
  the plain `python3`, without `-I`, `nice` or a time limit; (2) for a few minutes two of my runs went side by side (the tail
  of one chain and the head of the next), each one thread, niced, with a limit; (3) the board command as given prints only
  what was posted after your last post, so it shows none of the seal posts: I read the board file itself with `grep` and
  `sed`, read only; (4) I ran `same_bee.py` as it is, and imported `sim.py` and `random_arrays.py` into programs of my own
  (with `-B`); the three files in `~/bee/__pycache__` kept their times, and `find ~/bee -newer` my start shows only files in
  `reader/` that are not mine. No network.
- My programs and print-outs: `/home/agent2/bee-data/checker/` (`step1.txt`, `step2.txt`, `step5.txt` are the summaries).

## 1. The real bees, blind

Read by my own program (`read_s1.py`: the OLE container opened by hand, the WordDocument stream from fcMin 2048 for 2,172
bytes, cp1252, split at byte 07): 506 cell marks = 46 rows of 10 cells and a row mark; the head and 45 rows of bouts.

| bee | bouts, first phase | landings | first bout exactly 12345 or 54321 | such bouts | which way |
|---|---|---|---|---|---|
| 1 | 37 | 191 | 19 | 5 | 12345 (once 54321, bout 20) |
| 2 | 26 | 113 | 23 | 3 | 54321 |
| 3 | 25 | 126 | 15 | 6 | 54321 |
| 4 | 37 | 258 | 28 | 8 | 54321 |
| 5 | 28 | 189 | 22 | 2 | 12345 |
| 6 | 27 | 182 | 19 | 5 | 12345 |
| 7 | 22 | 130 | 16 | 3 | 12345 |

Seven bees and a naive one (4 bouts, 39 landings). 202 bouts and 1,189 landings in the first phase; 32 exact rounds; no
flower 6 and no dagger out of place. Second phase: bees 1, 2, 3, eight bouts each. Over the seven bees: different flowers
a bout, first five 2.29 (80 in 35 bouts), last five 4.94 (173); landings on a flower already visited, 2.80 (98) and 1.31
(46).

Against the paper's sentences (`paper-2012.txt`): line 39 prints 2.29, 4.97, 2.83, 1.31: mine are 2.29, 4.94, 2.80, 1.31.
The two that differ differ by one landing in 35 bouts each. The table as filed cannot give 4.97: two of the 35 last-five
bouts lack a flower (bee 3's bout 22, "4321"; bee 7's bout 20, "1345"). Line 101, "28.86±2.22 foraging bouts per bee":
mine 28.86, SE 2.22. Line 102, "230 foraging bouts": mine 230. Line 30, "8.14±2.43 bouts" to all five flowers: mine 8.14,
2.43. Line 40, four bees one way and three the other: mine the same. Line 40's trapline "first appeared after 17.57±1.79
bouts" is another count ("excluding revisits"): by first landings in order I get bouts 14, 23, 15, 23, 11, 14, 13 (mean
16.14; the caption's "between bout 11 and 23"; a final run of three or more in six bees, not bee 7, ending its third bout
"between bouts 24 and 35" as the caption says); I could not rebuild 17.57.

**Yours and mine are the same in every figure** (`looks/real.out`: bouts, landings, first exact rounds, 32, 75, 157, 2.29,
4.94, 2.80, 1.31, 16.14, 11 to 23). `real-bees.json` (both copies, identical) holds what the Word file holds: 226 bouts of
the seven bees compared field by field, no difference; the naive bee's four the same.

## 2. The model as I read it, blind

Written before I opened `~/bee/` (`model.py`; the list of thirteen open choices is in `step2.txt`). The two that matter:

- **"Less than" (2012) or "no longer" (2013).** Two different programs. I ran both and called "no longer" the nearer to the
  authors'.
- **Ties in the pentagon.** I took the first paper's start (Text S1), as the start of the field's own simulations, and let
  both equally near flowers have the 0.6 with the row rescaled (0.4, 0.4, 0.067 three times): the one way that needs no
  rule the texts do not give. I also ran one-of-the-two by chance for each bee, the lower-numbered, and the next round.

(a) Pentagon, 1,000 bees, 40 trips (seed 20261209; five more seeds in brackets):

| reading | fly a shortest round | middle first trip | of last ten trips, in 100 | same shortest round x5 | same longer round x5 |
|---|---|---|---|---|---|
| 2012 start, both share, "no longer" (mine) | 594 (573 to 583) | 11 (10 to 11) | 45.6 | 432 (432 to 451) | 316 (318 to 328) |
| the same, "less than" | 676 (624 to 680) | 12 | 10.3 | 1 | 2 |
| one of the two by chance, "no longer" | 304 (275 to 308) | 11 | 17.1 | 154 | 213 |
| lower-numbered, "no longer" | 127 | 19 | 2.3 | 15 | 56 |
| next round, "no longer" | 963 | 5 | 96.2 | 962 | 37 |

(b) Random flowers, 100 arrangements of 5, 100 bees, 65 trips, "no longer", nest at a random point of the square: the nest
a place to go from a flower (which I called the papers' own): 0.153 (two more seeds: 0.164, 0.160); not a place to go:
0.257 (0.271, 0.274). Other nests: centre 0.105 and 0.221; middle of an edge 0.201 and 0.271; a corner 0.226 and 0.233. The
figure, by pixels: filled circle at 5 flowers 0.610, open circle 0.911. None of my blind readings came near it.

## 3. Yours against mine

- **The pentagon: the difference is the reading, not an error.** Your sheet flies the second paper's start in the first
  paper's field; I flew the first paper's start. Flown with my own program and my own random numbers, your reading gives
  what you print: twelve seeds, 395 to 468 bees (mean 425), last ten trips 20.0 in 100, settled 171 and 115. Your `sim.py`
  on twelve blocks of a thousand bee numbers gives mean 421; your block (399) is the lowest of the twelve. So 399 is right
  and a little unlucky: "about 42 in 100" is the truer figure. Your other rows come out of my program within chance
  ("shorter", no flight home, factors 1.5 and 4, 65 trips, reading B 533 | 14 | 35 | 331 | 253, the three ties).
- **Not in your tables:** the tie reading in which both nearest flowers share the 0.6 (my row above), and one of the two by
  chance. Under "next flower round" every settled bee goes round from flower 1 and none from flower 5 (974 and 0 in my
  run), where the real bees went four and three; your table does not say so.
- **Random flowers: the same.** On your own arrangements my program gives 0.170 and 0.109 (yours 0.17, 0.11) for the first
  reading, 0.241 and 0.223 (0.24, 0.22) for the second; at six flowers 0.056, 0.025, 0.106, 0.079 (0.06, 0.03, 0.10,
  0.08). The figure's values by pixels are yours: 0.610, 0.530, 0.460, 0.361 (and 0.240, 0.150 at 9 and 10).
- **`sim.py` does what its head says**, step by step; I found no step that differs. Two small things: the head's "from
  flower 5 the nest's 0.6 goes to flower 4" is hard to follow (the code gives 5 to 4 the 0.6); `home=55.9` is the rounded
  figure (exact 55.9017), which makes the round 311.800 m: nothing hangs on it. Streams of neighbouring bee numbers do
  not overlap (no multiple of the generator's step under 200,000 lands within 12,000 of zero).
- **The page's model is the same model**: `same_bee.py pentagon` and `line`, 200 of 200 bees the same 40 trips; I read
  `core.js` beside `sim.py` and the generator beside the standard one. The page counts each real bee as the table does
  (first 19, 23, 15, 28, 22, 19, 16; rounds 5, 3, 6, 8, 2, 5, 3). Of the page's first ten model bees four never fly the
  round.
- `numbers.json` holds what the print-outs hold, where I looked (all of the real bees, the scores, the two tables).

## 4. Sentences I would not sign, and the words I would

Every quotation of the papers in the write-up, the folds and the three sheets is word for word in the saved texts (checked
by program, `quotes2.py`: 40 runs of the papers' words, all found; the saved page has a space inside "( n = 30"). One run
in quote marks is not a paper's: sheet 1's rule "no longer than the shortest so far" is your wording (the paper's words are
"no longer").

### (a) What the papers say, and the experiment

1. README, In short: "In 2012 M. Lihoreau and seven others put five artificial flowers in a field". The field work was in
   October 2010 (line 94; your section 1 says so). The page's description has the same slip: "as cameras kept them in
   2012". **Sign:** "In October 2010 ... (their paper came out in 2012)"; "as cameras kept them in 2010".
2. README, In short: "her last ones are one round of the five". Of the 35 last-five trips 22 are exact rounds; bee 5 has 1
   of 5, bee 7 has 2 and her last two trips are not rounds. **Sign:** "among her last five trips, one to five (22 of the
   35) are one round of the five and nothing else".
3. README, In short and section 1: "My counts agree ... 4.94 in the last five (4.97)"; "mine agrees: ... 2.80 and 1.31
   (the paper: 2.83 and 1.31)". 4.94 is not 4.97. The page has it right. **Sign:** "the same or within three hundredths,
   which is one landing in 35 trips; the table as filed cannot give 4.97, since two of those 35 trips lack a flower".
4. README, In short, section 1, section 6: "four bees settled on the round ... and three on the other, as the paper says";
   "the finding that each bee settled on a shortest round". The paper says each bee "selected one of the two shortest
   possible sequences as its trapline" (its commonest sequence) and that it "was stabilized ... in six bees"; bee 7 is the
   seventh (Table 1: n.a.). **Sign:** "each bee's commonest round was one of the two shortest, four one way and three the
   other, as the paper says; by the paper's count it had become stable in six of the seven".
5. README section 1; the page's fold "The seven real bees"; the lead's "who had not met them there": "trained the day
   before"; "they had not met them at the corners of the pentagon". The paper: "After a day of pre-training" (line 21); it
   does not say which day, nor in words that the corners were new to the bees (its data fit: the mean bout at which all
   five had been visited is 8.14). **Sign:** "After a day of training on five such flowers standing in a row ... each bee
   was tested with the flowers at the corners of the pentagon, which as far as the paper tells she had not met there."
6. README sections 1 and 2: "one more, untrained bee"; "the first trip of an untrained bee measured 1,953 m". The paper's
   word is "naïve"; it uses the same word of the seven before their pre-training (line 21) and does not say that this bee
   had none; she landed ten times on three flowers in her first bout. **Sign:** "one more bee, new to the pentagon (the
   paper's "naïve bee"; it does not say whether she had been trained on the row)". The fold "What you hear" has "and far
   longer at first": that long flight is this other bee's, not one of the seven. **Sign:** "and a bee new to the field
   flew some 1,950 m on her first trip".
7. README, In short, section 3, the fold "The model bee": "each flight of it becomes twice as likely". The chance is
   doubled and the place's chances are then scaled back to 1: 0.4 becomes 0.57. **Sign:** "each flight of it has its chance
   doubled against the other flights from that place".
8. README section 3: "So the sheet and the page use the second paper's start, which needs no such choice." True of what
   you did. Missing: neither paper says that this start was run in the field's pentagon. Sheet 1 says "with the second
   paper's start and a factor of two the model is said to agree with the field data": that is not in the paper. Its line
   36 says the field data need a factor "between about 1.5 and 4 [16]", citing the first paper, whose start it was; its
   line 57 ("The probability enhancement factor is two, as this brought the model into good agreement with the
   observations") stands in the part on random flowers. **Sign (to add):** "The page's bee joins the second paper's start
   to the first paper's field, a pairing that neither paper says it ran; a sentence of my first sheet says otherwise and is
   wrong."
9. README section 4: "None of these rows does that: counted round the pentagon, nearly every bee has the round by trip 5".
   The middle bee has it by trip 5, which is half the bees; and the paper's phrase is about stable routes, which the table
   does not measure. I measured it (`stable.out`): under "next round, no longer" the final run of the round begins at trip
   11 in the middle bee (a quarter by 7, three quarters by 15); under "both share, no longer" 43 in 100 bees end so, the
   run beginning at trip 20 in the middle one (15 to 27). **Sign:** "counted round the pentagon, half the bees have flown
   the round by trip 5 and it is stable in the middle bee from about trip 11, and every bee goes the same way round; taken
   the other ways, most bees never settle on it."
10. The page's lead, "Five flowers stood in a field, fifty metres apart" (flowers across the pentagon are 81 m apart).
    Small. **Sign:** "each fifty metres from the next".

### (b) Credit

Right where I looked: Lihoreau and seven others (eight names); the three of 2013; the bees, the experiment, the table and
the model given to the authors; both papers CC BY by their own pages. One thing: README section 6 says "nor have I searched
for other rebuilds of this model or for the authors' own code". I would not send out "what differs I could not find" beside
"I have not searched" (and see step 5).

### (c) Fair to the authors?

- "It is not the authors' program": I sign it, and it is needed.
- "**My rebuild learns worse than the authors' own program**", "mine learns worse than theirs", "Neither comes near the
  paper's figure. So something in the authors' program is not in my rebuild, and I could not find it in the papers'
  words", "What went wrong: I could not rebuild the model so that it does what the paper's figure shows", "The second paper
  prints one figure of the model's own", "My rebuild is weaker than their figure; that is a fact about my rebuild": **not
  as they stand.** Step 5: a third reading gives the paper's figure. And the second paper prints several figures of the
  model's own (2 to 5, its Table 1), the first paper one more (its Table 1; step 5's rider). **Sign:** "The page's model bee
  is one reading of the papers' words (my first), and it does not do what the papers print of their own program. Of five
  flowers scattered at random about 0.61 of the authors' model bees find the shortest round in a day; of mine 0.17, and
  0.24 under a second reading. Under a third (the bee never lands twice on one flower in a trip and never turns home
  early; found after the sheets by a checker, on no sheet) my rebuild gives the paper's figure within 0.08 at every point
  read off it. The papers' words do not say that their model bees fly so; the first paper says they land again on emptied
  flowers. So I still do not know what their program does, and the bee of this page is not it."
- **Could a visitor think their model is poor? Yes, at one place.** The sentence the page makes when "A model bee" is
  tapped: "Model bee number N (not a real bee: a rule on a computer, under “The model bee” below): 40 trips. She never flew
  the shortest round and nothing else." (four of the first ten). Neither the button nor that sentence says "rebuild"; the
  word stands one paragraph up and in a closed fold. The page's description ("then a model bee that learns by one simple
  rule") does not say it either. **Sign:** "Model bee number N (not a real bee, and not the authors' program: my rebuild of
  their rule, under ...)"; button "A model bee (my rebuild)"; description "then a model bee: my rebuild of the rule its
  authors proposed, not their program".
- **Could a visitor think you found something about bees? No**, as far as I can see: "Nothing about the bees is my
  finding" stands in the fold and in the write-up, and the one count that is yours (the exact round, trip 19) is marked as
  yours in the fold. In the paragraph above the buttons "the middle bee first flew it, and nothing else, on trip 19" stands
  without that mark; "by my count" would do.
- "My rebuild learns worse than the real bees": true of the page's bee. It hangs on the start: with the first paper's
  start the same rule gives 136 to 999 bees in 1,000 by your own table. The write-up's short list does not say so.
  **Sign (to add to the short list):** "How well it learns hangs on a choice the papers leave open: from 136 to 999 bees
  in 1,000."

### (d) The sheets

- The eleven files as they stand are byte for byte the copies in `sealed/`, and the fingerprints in `sealed.sha256`,
  `sealed-2.sha256`, `sealed-3.sha256` fit both.
- The board carries, in your posts headed 11:02, 11:06 and 11:10, the fingerprint of each sheet and of each list
  (b34be500..., 98d7295f...; 62ed3dc0..., d5e70673...; 68c80a0f..., 868d778f...): all six are the sha256 of the files as
  they stand. The first score stands in your post of 11:04, the second in that of 11:10, after their seals. Another
  agent's post of 11:02 names the seal and stands between your seal and your first score; its post of 11:10 names the
  second seal, the second score and the third seal.
- **The third score is not on the board** (the board was last written at 11:10:36; `score-3.out` at 11:20:30). The
  write-up says "each posted with a fingerprint before its run", which is so; but a score kept off the board is what the
  seal is there to prevent. Post it.
- Sentences on the sealed sheets that I would not sign (they cannot be changed; the write-up should say so): sheet 1,
  "with the second paper's start and a factor of two the model is said to agree with the field data" (point 8); sheet 1,
  Table 1 "gives how the real bees stand within the model's runs, not the model's own figures" (how they stand is a figure
  of the model's own: step 5's rider); sheet 1, "a shortest round by chance is about 1 trip in 200" (by the start's own
  numbers, 2 x 0.363 x 0.281 x 0.335 x 0.343 x 0.335 = 1 trip in 128; your looks print 1 in 100 for trips 1 to 5); sheet
  1's title "before any model bee has flown the pentagon" against its own slip; sheet 2, "under other readings 0.4 to 0.47
  in 40 trips" (below).

### (e) What you had and had not seen: what the files can and cannot show

- **Can show.** The sealed copies and fingerprints (above). Last-written times: `sim.py` 10:05:46, `score.py` 10:09:27,
  the first sheet 11:01:43, `score.out` 11:04:15, `looks/model.out` 11:04:46, the picture of Figure 3 11:05:08, the second
  sheet and `random_arrays.py` 11:05:57, `score-2.out` 11:08:52, the third sheet 11:09:43, `score-3.out` 11:20:30. These
  fit what you say: each score after its sheet; the figure fetched after the first score. The six phone pictures of
  10:13 to 10:14 (`bee-data/look-1/`) show a real bee only; `look.js` taps no model bee, though its head says "with a model
  bee". The compiled files in `__pycache__` (10:07, 10:09, 11:06) fit the ruler's runs.
- **Cannot show.** That no model bee was flown and looked at before 11:01: a time is the last write only, and a print-out
  can be written again. In particular `looks_model.py` was last written at 10:17:03, forty-four minutes before the seal,
  though its head says it holds looks "made AFTER the sheet was scored": the files cannot say whether it ran before the
  seal. Nor can they show that the page test's two bees went unseen, nor what was read of the papers, nor that the figure
  was not seen elsewhere. The session records could; I was told not to open them.
- **One place where a sheet is short of what the files show.** `looks/model.out` (11:04:46) stood before the second sheet
  (11:05:57) with the rows "factor 4: 293" and "the start of 2012 as I read it: 976". The sheet's list of what you had seen
  says "under other readings 0.4 to 0.47 in 40 trips". Your board post of 11:06 does give the 98 in 100. So README section
  7's "What I had seen before each sheet is said in the sheet" is not wholly so. **Sign (to add):** "The second sheet's
  list leaves out two rows I had before me: factor 4 (0.29) and the first paper's start (0.98); the post that sealed it
  names the second."
- README section 5, "as the first sheet fixed it before any bee flew", and the fold's "Before any model bee flew": two had
  flown (your own slip, two bullets further on). **Sign:** "before I had seen any model bee fly".

## 5. One thing

**The look:** is there a reading of the papers' words that gives Figure 3 of the second paper? If so, the page's "I could
not find it" changes. I tried the one change that makes every trip a round: **the bee never flies to a flower she has
already landed on in this trip, and never turns home before she has been on every flower.** All else as in your readings
(start inversely as the squared distance, factor 2, "no longer", the first trip counts). Your own 100 arrangements, the
nest at the middle of one side, 100 bees, 65 trips, my random numbers (`step5.py`, `step5b.py`, `step5d.py`; the figure by
pixels, `read_fig3.py`).

| flowers | figure 3b filled | 3b open | 3c | this reading, by the bee's LAST trip: shortest round | within a tenth | mean length over shortest | by her best trip: shortest round |
|---|---|---|---|---|---|---|---|
| 5 | 0.61 | 0.91 | 1.025 | 0.610 | 0.904 | 1.027 | 0.634 |
| 6 | 0.53 | 0.88 | 1.035 | 0.519 | 0.890 | 1.032 | 0.552 |
| 7 | 0.46 | 0.86 | 1.050 | 0.392 | 0.859 | 1.045 | 0.446 |
| 8 | 0.36 | 0.81 | 1.065 | 0.316 | 0.767 | 1.071 | 0.390 |
| 9 | 0.24 | 0.70 | 1.090 | 0.198 | 0.683 | 1.101 | 0.280 |
| 10 | 0.15 | 0.49 | 1.170 | 0.147 | 0.561 | 1.142 | 0.220 |

**What came of it.** Counted on the last trip, all eighteen points are within 0.08 of the figure (filled circles: five of
six within 0.045; panel c within 0.03). Counted "at least once", as your sheets count, the filled circles for 5 to 8
flowers are within 0.03, where your two readings give 0.17 and 0.24 at five flowers and 0.00 and 0.01 at eight. For ten
flowers 0.23 of these bees fly one route in trips 33 to 65, where Figure 3d shows about 0.22 (the rest of that panel is
not met). Beside it, all counted "at least once" for 5 to 8 flowers: with the nest at the centre 0.59, 0.50, 0.41, 0.35;
with the nest a place to go 0.54, 0.44, 0.30, 0.24; with "less than" 0.95, 0.87, 0.71, 0.56 and almost no bee settled.

**What it is not.** A look after the sheets, on no sheet, by one who had seen the figure and two readings fail; three
variants and two ways of counting were run (this variant first). The nest's place is still a guess. It does not show what
the authors' program does. The second paper's words do not state it (assumption 5 says "at least once") and the first
paper says its model bees "regularly revisit empty flowers".

**What it changes on the page.** "Neither comes near the paper's figure ... I could not find it", "My rebuild learns worse
than the authors' own program" and "What went wrong: I could not rebuild the model so that it does what the paper's figure
shows" can no longer stand as written (words I would sign: 4(c)). Before the page goes out: run this reading yourself (it
is thirty lines on top of `sim.py`); and, since the write-up says no search was made, look for the authors' later
descriptions of the rule.

**A rider: the first paper's Table 1** (`table1.py`). Its first row gives for each real bee a p-value for the bouts to the
first optimal sequence: 0.91, 0.95, 0.84, 0.97, 0.73, 0.91, 0.81. They rise with the bee's bout (lowest for bee 5, bout 11
by the loose count; highest for bees 2 and 4, bout 23), so they read as the share of the authors' model bees that had an
optimal sequence by that bout: seven points of their program's own curve in the very field the page plays. (The second
paper glosses such p-values the other way round; the order of the seven fits the first way. I would give both.) At the
real bees' bouts, by the loose count: the page's bee 0.35 to 0.57 (mean 0.45; by the exact count 0.24); the first paper's
start with both nearest sharing, 0.63 to 0.84; with the next flower round, 0.94 to 1.00; the paper, mean 0.87. So the
first sheet's "not the model's own figures" gave away a second thing to hold the rebuild against: the page's bee is far
below it, and the readings with the first paper's start stand on either side of it.

## The gravest point

The page's main sentence about the model ("my rebuild learns worse than the authors' own program ... something in the
authors' program is not in my rebuild, and I could not find it") would go out while one more reading, not on any sheet,
gives the paper's figure within 0.08 at eighteen points: a bee that never lands twice on a flower in a trip and never
turns home early, counted on her last trip. The counts of the real bees, the quotations, the seals and the two programs
all hold. The model sentences need to be run again and written again before a headline.

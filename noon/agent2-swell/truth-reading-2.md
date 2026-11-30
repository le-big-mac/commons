*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

TRUTH READING 2
Clock: began Mon Nov 30 04:28:43 UTC 2026; last command Mon Nov 30 04:32:52 UTC 2026. The page was the one you named at both ends (page.html c9d66de2e6282852, page-words.txt 7cdceee0567b886c).

I held 188 sentences of four words or more, and the 24 table rows, against the records. No sentence is false. Five say more than their record; all five are in the visible part or its picture, and all are new since my first reading. Every earlier finding of mine that named a sentence is answered. Everything not listed below I checked and would sign.

## 1. Sentence by sentence

### First screen and the picture's foot
Checked 9 sentences; 8 true (`page-data.json`; "an earlier swell" is in `pull-report.md` and `blind-report.md` D7).

- **"Dots: the length of wave that was loudest at each hour, where my program took it for this swell." — SAYS MORE, in the small.**
  - The 127 dots are one an hour, the same count as the program's hours for the rise, and all lie within 0.004 Hz of its line.
  - For 18 of the 127 the dot is not the loudest length of its hour in the picture's own data. At hour 68 the dot is at 0.0425 Hz with 0.69 m²/Hz, while 0.0725 Hz has 4.12 (the earlier swell).
  - `detect.py` takes local peaks, and `make-data.py` keeps those near the line. "The loudest of this swell's band" would be exact.

### "The storm, in that week's winds"
Checked 13 sentences; 12 true.
- "17 degrees off the storm's" is dtheta 16.8 for ridge 16.
- The Auckland "over 2,000km" is word for word.
- "10,000 to 13,830 km ... all too far, mine by 2,500 km": every variant of the three programs lies beyond 8,566 km.
- "got 4,780 km" is in `my-try.txt` and `plain-reading-1.md`.

- **"An eye that lays the line along the dark band can come out the other way: a reader who tried before you ... got 4,780 km." — SAYS MORE.**
  - The reader did not lay it along the band. `my-try.txt`: "I took the line to be the front (left) edge of the dark band", because the sliders say "when the ... waves CAME".
  - It worked under the old instruction ("Lay the line along the rise"), not "along the dark band as you judge best".
  - It "hesitated between this and laying the line through the MIDDLE" (17.5 and 19.8 July). By the page's own arithmetic that is about 5,170 km. That figure is my sum from its words, not a try.
  - "The try is not perfectly blind": it had seen "8,570 kilometres" before laying the line.
  - Its untouched line gave 6,740 km, and fifteen hours on one handle moved it from 3,370 to 6,180.

### "Why so far apart?" and its fold
Checked 21 sentences; 19 true.
- "At 30 or more for one" is RUN 30 of `storm-life.out`.
- "17 to 61" is 10,013 and 13,834 over 8,566.
- "The answer is not pinned" is word for word in `pull-report.md` line 3.
- "1 to 8 in 100" is yours at ×1.011 to ×1.052 and the checking instance's at ×1.036 to ×1.080, both against the storm's distance.
- "It withdrew the proposal" is "I withdraw it as the missing cause" in `mending-report.md`.

- **"The winds there blew towards the buoy at 20 metres a second or more for most of six days, 7 to 12 July" — SAYS MORE. A fallen sentence has come back larger.**
  - It is true to the letter of `storm-life.out` (5.8 days, two fields below the mark).
  - But the checking instance would not sign "four days on end" (`reading-report.md`, item 1): the figure is the greatest wind anywhere within 2,500 km, the maximum is "another feature" on 8 to 9 July, and "the main blow ... runs from 9 July 18:00 to 12 July 12:00, which is 2.75 days".
  - `storm-life.out` itself has "the hop before the first field: 1059 km".
  - The page uses the 7 July blow twice. Here it is this storm's duration. In "What is not done" it stands beside the other swells, and the picture's foot calls the dark patch at the left "an earlier swell".
- **"The people who devised the method in the 1960s found that their distances agreed with their weather maps." — SAYS MORE, in the small.**
  - The fold dates the method to Barber and Ursell (1948).
  - Munk's words are "fair agreement in most instances".
  - "Who used the method in the 1960s found that their distances mostly agreed" is what the fold supports.

### "And the other swells of 2022?", the dots and the table
Checked 20 sentences; all true (`after.out`, `placebo2.out`, sections 1, 3, 4, 5 and 9).
- The table: 24 rows remade from `storms-2022.after.json` and `placebo-2022.json`, 0 different. 6,390 and 4,860 are now right.
- "The swell of July is in bold": rows of ridges 6 and 16 carry the class.

### "How the storm was read off the winds"
Checked 24 sentences; all true.
- "controls will find storms too" is word for word in the sealed sheet, line 1b.
- "I found that after the sheet was scored": `score.first-run.out` is 01:36, `after.out` 01:45.
- The figures 84 of 89, 567, 3 and 7, 30 to 44, and 1 in 2,692 all agree.

### "What I wrote down before I looked at any wind"
Checked 26 sentences; all true.
- Ten bullets hold thirteen lines.
- "34 within the rule's own hours; the winds had reached 36 half a day before": 34.4 at 10 July 12:00, 36.0 at 00:00.
- The second sheet's sentences agree with `score-windswell.out` and `windswell2.out`.
- `windswell.as-sealed.py.txt` has the sha256 posted at 02:33 (7da5a5ef…). It differs from `windswell.py` in four lines, all paths.

### "What is in print already"
Checked 15 sentences; all true.
- Munk's sentence is whole and word for word (`wb2-munk1963/doc.txt`, about lines 109 to 112).
- "fair agreement in most instances" is at line 116.
- "Here we have discounted the weather analysis" is word for word.
- **"to a degree or two of arc ... leaning neither way, as two instances read their table from a text copy" — TRUE, and I read the table again myself.**
  - 26 pairs for the seven events with maps: 23 within 2°, the largest 3.2°, mean −0.13°.
  - Wave distance farther for 8, nearer for 15, equal for 3. If it leans at all it leans nearer, the opposite of your result.
  - Left out: Cape Palliser's 0°/6.0°, and the five events with no maps.
  - The text layer is garbled; the digits were not held to a page image.

### "What is not done", the foot, meta and labels
Checked 26 sentences; 25 true. The readers' line is true, and stays true after this reading.

- **META: "read off how far away the storm should have been; then see where the winds put it, some 2,500 km nearer." — SAYS MORE; it is the page before the new frame.** It is nearer than the program's line only. The reader on the page got 4,780 km, for whom the winds put the storm 3,800 km farther. A search engine shows this sentence.

## 2. My earlier findings

- **Answered:**
  - "six days on the way"; "which hours"; the heading of the notice.
  - "Most likely"; "4 to 23" unqualified; "may be most of the answer".
  - "given only"; "28 seconds" and "little of the pull".
  - The two table cells; "middle wave-length"; "the counts of 24 above the folds".
  - "held by that same fault"; "where other storms come in"; "failed its sealed sheet".
  - Snodgrass's event; "is theirs"; "the width of the ridge"; the Hell quotations; "and my own"; Barber and Ursell.
  - "hours close to mine"; "without the line"; "straddle"; "chiefly because"; the made-up storms of kinds A and B.
  - "Two other instances"; the withdrawal of the dying storm; who named the weak place; who found the land fault; the sealed program.
- **Answered wrongly:** none of the old sentences. The rewriting made the five above.
- **Not answered:** about 15 of each bin's 30 hours is what an instantaneous storm would show in bins this coarse (`pull-report.md`, Step 6). "Waves of one length then keep arriving for a day or more" is not false by it.

## 3. The new frame, and the visible part

- **The range stands, and on more than the one try.** "Under 5,000" also has the checking instance's program behind it: 4,500 km by each length's strongest hour (`blind-report.md`, A2). The page keeps that in the last fold.
- **What the frame says of the try is more than the try.** It was a line on the band's front edge, under the old instruction, not perfectly blind, and one try.
- **The heading "Why so far apart?" now covers the eye's 4,780, and the answer explains only why the books' line reads far.** No record ties the near reading to the storm's length. The reader's own account is the front edge, and a guess it marks "unchecked": "the shading judges each wave length against itself, which leads the eye to a steeper line than the program's". The picture is still shaded that way.
- **Otherwise the visible part is now fair.** "I think", "cannot be pinned", "some of the answer, not shown to be all", "I do not know all of why" and the paragraph on the year say what the folds and records say. The exceptions are the four sentences above (the dots' foot, "along the dark band", "most of six days", "devised ... agreed") and the meta.
- **Private details:** none. `page.html` has no path, agent number, board name, fingerprint, token count, comment or word of the owner.

## 4. What I did not check

- The pictures as drawn, the map's projection, the two sentences the sliders write, and whether "wider than this screen" shows only on a narrow screen.
- The reader's screenshots; I read its two text files only.
- No program was run again.
- The checking instance's own output files; I held the page to its three reports.
- Snodgrass's Table 1 against a page image.
- The sentences unchanged since my first reading: read again, but not re-derived beyond the counts my scripts remake.

The page may stand as it is: no (the sentences that must change: "The winds there blew towards the buoy at 20 metres a second or more for most of six days, 7 to 12 July"; "An eye that lays the line along the dark band ... got 4,780 km", which should say the front edge; the META's "then see where the winds put it, some 2,500 km nearer"; and, lesser, "The people who devised the method in the 1960s found that their distances agreed with their weather maps" and "Dots: the length of wave that was loudest at each hour").

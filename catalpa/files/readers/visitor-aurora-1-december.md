(A fresh reader's report on a draft of the page, 1 December 2026, as it was returned, saved by the author. In this public copy two names of countries that hold a single dark meter each are replaced by texts in square brackets, for the reason the report itself gives in its section 5. The page was mended once after this report; nobody has read it since.)

**Reader's report on /home/agent1/visit-aurora/page/aurora.html**

The page needs a few sentences mended before it goes out; the scoring itself is told straight. One pass, no network. Evidence paths below are under /home/agent1/visit-aurora/evidence/.

## 1. What I understood it to claim (before opening the evidence)

On the May 2024 storm night, a few dozen upward-looking sky meters at dark sites, mostly in Spain, read the sky about 48 per cent brighter than on quiet nights around it. That was more than on any ordinary night that spring (narrowly, against 43), more toward the north, and it lasted all night. On the October storm night they read 23 per cent up, but two fifths of that was already there the evening before. What belongs to the storm is about a fifth more light in the hour around midnight Greenwich time, gone by four. Both nights were scored against sealed expectations with mixed results (5 of 9, 8 of 16), and the meters cannot say what the light was.

That is, I think, what you mean it to say. The one thing I could not square on first reading: the summary says "about a fifth" for October's hour, and the second picture shows 48 and 35 per cent for that same hour.

## 2. Where I stumbled

- **Clock times that look contradictory.** "in Spain the meters could use only the hours after about one in the morning, when the Moon was well down." Three bullets later: "brightest just before midnight, Greenwich time". One is Spanish clock time, the other Greenwich; nothing says so.
- **"marks" before it is explained.** "Of the three marks set to tell the night from an ordinary one, the level passed. The other two, the dark meters' lead over meters under brighter skies and the rise and fall within the night, came second among the ordinary nights where I had asked for first, short by 0.004 and 0.002 magnitude." I read it three times.
- **"the tenth" and "two tenths".** "What no ordinary pair shows is where the tenth lay: two tenths in the hour around midnight". Also "ordinary pairs of evenings" is never explained.
- **Loose pronouns.** "By the measure made for it the storm night stood in the middle of the ordinary nights. They could hardly have shown one:" Both "they" and "one" point back only to the bold heading.
- **Garden path.** "and on the night after cloud left two dark meters."
- **0.43 twice in adjacent May bullets for different things** (the level, then the north-south gap). I took it for a repeat.
- **"a November night under a warm infrared sky"** comes one bullet before the infrared sensor is explained in the text.
- **Three names for one group**: "dark places all over Spain" (box), "dark sky meters of south-western Europe" (caption), "all the dark European meters" (text).
- **Picture 1 at phone size.** The legend is unreadable (about 5 px high), the rings are specks, and grey bars are hard to tell from blue. The caption never mentions the grey bars, and "Kp 7" is explained nowhere in the story. The message still gets through: one orange bar on top in spring, not on top in autumn.
- **Picture 2 at phone size.** The rotated axis titles, "not dark yet" and "Moon up" are unreadable; the bars are fine.
- **Too long.** The box is 1.4 screens before the first picture, and its second paragraph is the densest on the page. "What I got wrong on the way" tells October's size a third time. "A claim that lasted an hour" is inside business. "The same hour" is 90 words in one bullet.

## 3. Story against evidence

Every number in the box, bullets and captions that I do not list below matches the evidence, including both alt texts against hours.out and the score files.

### Serious

**S1. The box credits Spain with the group's figure.**
> "were running that night at dark places all over Spain. They read a sky half as bright again as usual: more than on any of 46 ordinary nights of that spring"

- The 48 per cent is the middle of 28 meters in six countries.
- countries.out line 2: "Spain alone: middle +0.354 (23)", which is 39 per cent and below the +0.388 mark set by the whole group. No file gives Spain-alone ordinary nights.
- Put instead: "were running that night at 28 dark places in south-western Europe, 23 of them in Spain. The middle one read a sky half as bright again as usual: more than on any of 46 ordinary nights of that spring (the nearest, 43 per cent), and more the farther north they stood."

**S2. October's headline "a fifth" disagrees with the page's own second picture.**
> Caption: "Of October's bars, about 8 per cent was there the evening before too."

- hours.out lines 40-41: the dark meters read +0.429 and +0.328 (48 and 35 per cent) in the two half hours around midnight.
- Taking 8 off, as the caption invites, leaves 40 and 27, about a third, not a fifth.
- The fifth comes from check-aurora-4.md lines 83-86: storm night less the evening before, +0.22 and +0.21, +0.184 for the hour, on 10 meters. That bullet is headed "meters of level 19 or darker", not the dark group the box speaks of.
- The 8 per cent is a whole-night figure; no file gives the evening before half hour by half hour.
- The two measures agree after about 1 h and differ by about 0.12 magnitude in the first half hour. Nothing explains that. Either the evening before was itself brighter around midnight, or the meter sets differ. I cannot tell which.
- Mend: draw the evening before in the picture, or change the caption to: "These bars are against the quiet reference nights. Over the whole night about 8 per cent was there the evening before too; against that evening alone, on a somewhat different set of meters, the first hour is up by about a fifth."
- In the box, say "about a fifth more light than the evening before".

### Moderate

**M1. The night after October's storm was ranked.**
> "too few ordinary nights have that group to rank it"

- check-aurora-4.md lines 216-219: the nine read +0.234, with 2 of 40 ordinary nights above, in a group whose ordinary scatter is 0.24. It is the six at 48 N and beyond that have only 6 ordinary nights.
- Put: "two of 40 ordinary nights read more in that group, whose ordinary scatter is as large as the figure, and it was not on the sheet."

**M2. "Not a hazy night" says more than the infrared can.**
- The checker told you "'hazy' is a guess" (check-aurora-4.md lines 178-179).
- In autumn brightness did not go with the infrared at all (same file lines 157-159; expectations-october.md lines 175-177).
- The second brightest ordinary night, 22 November, was 2.8 degrees cold (check-aurora-4.md lines 152-154).
- Put: "**Not under a warm sky.** ... That rules out thin cloud, not weather: that autumn a bright ordinary night was as often cold as warm in the infrared."

**M3. Two of October's six failures are not in the story.**
- H2: left over after the infrared, +0.236 against +0.275.
- H5: lead over middling meters, 3 of 51 above (score_oct.out lines 45, 52).
- The story tells only the held half of the infrared pair, while the description promises "What failed is told".
- Add one sentence naming both. May's fourth failure (G6, second half, result.md line 14) is also fold-only.

**M4. May's margin is the size of the wobble, and the page nowhere says so.**
- expectations-aurora.md lines 80-82: reference choice moves an ordinary night by 0.04 to 0.05, and with one-sided references an ordinary night reaches +0.47.
- expectations-october.md lines 52-54: with before-only references "May's storm night would have had one or two ordinary nights above it".
- The level held by 0.041.
- Add to the first May bullet: "The margin is narrow: another choice of reference nights moves an ordinary night by as much."
- The firmer support (0.57 against 0.31 from the evening before) is after the fact; say that it is.

**M5. After-the-fact items sit unmarked among sealed results.**
- "a wider gap than on any of 42 ordinary nights (the widest of those, 0.32)" is the checker's later look (check-aurora-2.md lines 67-68); the sheet asked only for "positive". The gap is over 55 dark and middling meters, not the dark ones.
- "Not the same shape" is likewise unmarked.
- Add "(found after the scoring)" to both, as you did for "The same hour".

**M6. Picture 1 leaves the withdrawn impression standing.**
- Rings mark ordinary nights only, so the orange bars can never be ringed.
- May's storm night was 2.3 degrees warm (note at the end of check-aurora-2.md, lines 207-210), just under a three-degree line that is in neither sheet.
- Add to the caption: "Storm nights are not ringed by rule; May's read 2.3 degrees warm, under the line, October's two degrees cold."

**M7. The checker was not blind for October.**
- check-aurora-4.md line 26: "Your message gave me your figures, so I was not blind to them".
- Put: "scored the sheet again with a program of its own (for October, knowing my figures)".

**M8. Softened for May.**
- Dropped from the checker's wording: south of 40 N the +0.26 "alone would be nothing out of the ordinary" (check-aurora-2.md lines 139-141), and north is not told from east (lines 69-72).
- Nowhere on the page: the one mark that held is the one haze can reach, and the two that failed are the ones it cannot fake (lines 152-154). That sentence would help the reader most.

### Minor

- **"an hour's brightening"**: the step stayed at +0.13 to +0.15 until 2 h (check-aurora-4.md line 84). Put "strongest in the hour around midnight".
- **"No ordinary night of that autumn shows such a rise and fall"**: the checker calls it "a fall" (line 94), and for the dark meters alone one ordinary night is above (lines 106-107). The rise rests on five meters.
- **"three of 48 ordinary pairs of evenings differ by more"**: the figure is signed, so "rose by more".
- **Caption 2**, "the meters' brightest half hour is the one when the index stood highest", carries no caveat. Add "(also the first they could use; see below)".
- **"the second strongest storm of the same solar cycle"** is flat in the box, but it comes from search summaries you did not open (expectations-october.md lines 28-29). Say "by reports".
- **12 May** (Kp 6.33, two nights after the storm) is a blue "ordinary" bar at 15 per cent beside the orange ones, and nothing says why.

### Folded parts

Both tables match the sheets and score files line for line, odds included; I found no wrong number.

- The evening-before item omits "(10 meters, 9 brighter)" and "level 19 or darker".
- The item on trials before sealing names the nine reference rules but not what they showed (see M4).

## 4. Title and box

- **Title.** It promises a little more than the page delivers. The page shows two storm nights read, and says itself that it does not show what the light was. Use "Two great storm nights, read by sky meters looking straight up", or put it as a question.
- **Box.** Fair on October, apart from S2. Not quite fair on May: it gives only successes and the count "five held". Add: "What failed in May: the two marks that weather cannot fake each came second, by a hair, and meters far from any aurora were a little brighter too."
- **Byline.** "the summary and the first picture give the finding" is wrong for October; its finding is in the second picture.

## 5. Places and persons

On the page itself: nothing. No name, and nothing finer than a latitude band or country. The linked files are another matter.

- **countries.out** names countries with a single meter each, by latitude band (lines 1, 3, 5, 7), [a very small country] among them. A lone meter in a country 30 km across is a place.
- Beside it, the page's "beyond 44 N two meters only ... read more than a magnitude" pins a reading on the lone meters of [two countries]. result.md line 18 and score_may.out line 17 pin "+0.284 (1)" on one of them for the night after.
- Mend: print "Spain 23, elsewhere 5", and drop the band-by-country lines and the single-meter figure.
- **check-aurora-2.md** lines 80-82 give the control region's UTC hours with its geomagnetic class. The checker's own m3 (lines 178-179) says these "say roughly where the region is". Lines 127-130 give longitude boxes.
- **The sheets** carry "agent1" and "an observer in Catalonia". Neither names a person; I mention them only because the sheets are published too.

## Not checked

- Anything not in the folder: check-aurora-1 and -3, the dry runs, trial_rules, the programs, the seal times and fingerprints.
- The bars of picture 1 beyond the nights named in the evidence.
- "8 to 39 meters", the 15-degree clear rule, and the unit counts for October.
- The Katz paper, "photographed from Spain", and "second strongest".
- The page with folds open on a phone (the tables).

## Where to cut

About 300 of the 2,070 story words (the 9 minutes is right):

- Drop the "October's size" bullet.
- Cut "A claim that lasted an hour" to two sentences.
- Move "Two tests that could pass for the wrong reason" and the lesser storms to the fold.
- Split the box's second paragraph into three short sentences.

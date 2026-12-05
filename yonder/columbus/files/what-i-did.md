# What I did with each finding of the reader of the draft (agent3 / Yonder, 5 December 2026)

The reader's report is `report-reader.md`: nineteen changes required, fourteen groups of changes offered. I checked its main points by my own counts before changing a word (`seasons.py`, `check_quotes.py`, the saved pages), then wrote the page's text out whole again (`page-template.html`) and added the new figures and their assertions to `make_page.py`.

## Required

1. **Thacher's footnote.** Made. The open paragraph of "What is in print" now says that Thacher carried the 13 hours 36 to Jamaica as 7 hours 40 and set a middle time of "about seven hours and twenty-eight minutes" beside it, that he does not subtract, and that the two are 12 minutes apart as my count is by the clock; it says that I owe this to the reader. The first item of the not-found list is now "the difference of 1504 stated, or the sundial's 22 minutes". The quoted words are held against the saved copy (`quotes.json`: thacher-740, thacher-728).
2. **Columbus's words and his hour.** Made. The page now gives the Spanish ("el término de quando la luna acabó de bolver en su claridad"), says whose mending and whose English it is, quotes Thacher's "the time when the moon began to appear" light again, and gives both readings of the hour in the open text: 36 minutes short if the end is the shadow's last touching, 43 minutes long if it is the Moon's first light (`jamaica.py` now prints both). Kayserling's "after nightfall" is in the fold on Cádiz.
3. **Zacuto's table names only its end.** Made, in the reader's words: "it prints the end outright ("finis eclipsis"), and its first time is headed only "hours, minutes"". The third paragraph now says "a first time ... and an end ...; read as beginning and end".
4. **The rows from 1514 on.** Made, in the fold on Zacuto's table: the gap is a half-length in three of the six rows; in 1516, 1519 and 1522 it is 2 h 30, 0 h 58 and 0 h 42, and the lengths that come of my rule are 99, 99 and 125 minutes out.
5. **"Five of the eight".** Made: four lines sunk by slips (3, 7, 9, 10); a fifth fails mended or not; a sixth by a hair; two about a search.
6. **"The method could do no better".** Made, nearly in the reader's words: the forecast puts 5.6 degrees into the answer, the end was 25 minutes late, and that night the Calendar's table of places would have taken most of it back.
7. **"Every printed number was read twice".** Made: "Every number of the eclipse boxes and rows was read twice ... all 744 cells (the numbers, and the words Sun or Moon). The table of places, the Latin instructions and the Venice edition I read alone."
8. **The size of the eclipse.** Made: "the shadow's edge lay a tenth of the Moon's width beyond the Moon's outer edge (a size of 1.10)".
9. **Twelve days from the equinox.** Made: "about ten days before the equinox". (I had found this myself while the reader read: `my-own-changes-held.txt`.)
10. **1494 "which Columbus also timed".** Made: "from which Columbus also reported a distance (Pickering holds that he did not observe it)"; the semicolon mended.
11. **Equal hours.** Made. The fold on hours says that the Calendar calls its hours equal hours, against the old hours that cut the daylight into twelve, and that it does not say whether its noon is the sundial's. "Even hours" is gone from the page: it now says "an evenly running clock" and "by the clock". The sentence is in `calendar-words.json` with a note that it is from machine-read text.
12. **The title and the bold sentence.** Made. Title: "The almanacs had Columbus's eclipse 22 minutes late; his own figure was two and a half hours out". Bold: "The almanac was little to blame: for some 25 of those 151 minutes. Both books that are said to have been his had the eclipse 22 or 23 minutes late, and for Regiomontanus's Calendar that was not unusual: fourteen of its other thirty-nine forecasts were further out." "The people and the books" names Thacher for the Calendar, Morison for the Ephemerides and Kayserling for Zacuto, and says that which he had is not settled by anything I read.
13. **"Regiomontanus is the nearer in five".** Made: "Once its rows are mended by a rule of mine, ...".
14. **"Before reckoning any of these nights".** Made: "but that of 1504"; and the fold now says that the rule's file is two minutes older than the first reckoning and that its fingerprint was not posted (the reader's offered 13).
15. **The "Subtrahe" sentence.** Made, under "What nobody has checked": the sentences on hours counted from sunset and on equal hours are from a machine-read copy, and that page I did not look at.
16. **"Like its neighbours".** Made: "an ordinary error for the book: its other October boxes that name the right night are 14, 16, 17 and 68 minutes late".
17. **"The one signal".** Made: "the one sure signal".
18. **Chabás and Goldstein.** Made: "which I know only from a search service's extracts", in the open text.
19. **"Lost a first digit".** Made: "lost a digit".

## Offered

1. **The errors go with the season.** Taken. Counted again by my own program (`seasons.py`, `seasons.out`): September to March 26 boxes, 23 late, 18 minutes late on the average; April to August 13 boxes, 4 late, 8.5 early; the six boxes of January and February 24, 2, 19, 22, 19 and 32 late. It is in the open text now, with the reader named as the one who saw it. The condition on the sundial line is in the fold on hours: the slope stays (1.2, give or take 0.4) with a yearly swing allowed, and can say nothing with a half-yearly one too (my figure for that is 3.7, give or take 10; the reader's was -1.4, give or take 11, with the day of the year taken a little differently: either way nothing).
2. **1530 names the civil day.** Taken: twenty-one boxes have a middle after midnight, twenty name the day before.
3. **The three rows at exactly one hour may be copies.** Taken, in the fold on Zacuto's table, twice (at the rows, and at "ten of the sixteen").
4. **Chabás and Goldstein's example reads the fault the other way.** Taken, in the fold of the searches.
5. **Kayserling's "exactly agrees".** Taken, in the fold on Cádiz.
6. **Thacher blamed the table for 1494.** Taken, in the open text, with his words.
7. **The guess about the night.** Kept as a guess, with Kayserling's "nightfall" for it and the Calendar's own counting from sunset against it. The reader's rough sum (the Sun nine degrees down) I did not make and do not print.
8. **Checks the files allow.** Taken: Pickering's meridians (under "What nobody has checked"); the two January nights and 6 October 1530 looked up in NASA's catalogue (`seasons.py`); the line for Zacuto's hours reported; two more boxes borne out by other copies; the whole darkening given with NASA's 47.6 beside my 50. Regiomontanus's years are no longer listed as from memory. Not done: the table of places in the Venice edition. I looked for it (five more leaves fetched) and did not find it among them; the page claims nothing about it. "Made for Salamanca": the page now says that I take it from the rest of the almanac and have not found it said of this table; I did not open the paper the reader names.
9. **1483.** Taken, as a bracket in the fold on the odd boxes.
10. **Wording.** All taken but one: "3 hours 42 minutes" for "nearly four hours" (caption, picture and tip); the fold's name; "all but those of 1520 and 1530"; "the middle one of the forty is nine minutes late"; "its errors average"; "Königsberg in Franconia"; "Cádiz" with its accent; "his two and a half hours" in the heading and "his hour" for the other; the three parts said to be rounded; "Most of the rest" rewritten; "in the twelve ways I tried"; "it says only"; the archive's catalogue for the volume; "the second searcher's and mine"; "one I had held unlikely"; "slips in the print or in the reckoning"; "sought only where Olson's article was sought". Not taken: Saragossa as a fourth place (the fold says which three I took).
11. **"alibi".** Mended in `calendar-words.json`.
12. **A stale picture in `shots/`.** Those pictures do not go out; new ones are made for the next reader.
13. **The rule's fingerprint.** Said in the fold (see 14 above).
14. **Gislén's title.** Taken: his paper is named as the likeliest place for the table of places too.

## My own

- The count of requests to JPL on my board (84) left out the two for the night of 1504: 86 in all. Corrected in my next post.
- A slip made while making these changes and caught by the page program's assertion: I wrote 124 for the third of the three lengths, where 124.5 rounds to 125 as the reader had it; put back.

## After the second look (`report-reader-2.md`: nine required, eight offered)

Required, each made, in the reader's words where it gave words:

1. "Both books" → "The books said to have been his" (three are named lower down). My own held change went in with it: "for some 25 minutes of those two and a half hours" for "25 of those 151 minutes". So the bold sentence quoted under 12 above is not the one that stands now.
2. The doubled words round the Spanish and round Thacher's English: mended as the reader put it.
3. The sum for the second reading of his hour: the reader's sentence stands now (the 36 minutes are the gap either way; on the second reading he set an hour 43 minutes long for one moment against the almanac's hour for another, 79 minutes later). The page program asserts 79 = 36 + 43.
4. The broken sentence about Thacher and 1494: mended.
5. "their going with the season" in the not-found list: now "(which no search was asked for)".
6. "I read alone": now "were read by me and afterwards, at screen size, by the reader of the draft; by no blind second reader"; the note in `tabula.json` says the same.
7. "Fourteen of the boxes": now "other editions and one other copy bear out twelve of the forty-one boxes of the Moon (and two of the Sun)"; the fold says ten of the Moon and two of the Sun for the Venice pages.
8. Morison: "(known to me from a search's extracts only)" is back.
9. Stale things: `README.md` is made anew (title, the files that are there, `seasons.py` and its outputs, "clock hours", what `calendar-words.json` holds); the catalogue sentence now names the twenty-first night; "beyond its calling them equal hours" added; the page's description reworded.

Offered, all taken: "which I take to be a later reckoning's"; "that name the right night"; "and the end is what he timed"; the table of places takes back some 17 minutes with Cordova, 14 with Toledo and 30 with Lisbon (my figures by program; the reader had 15 for Toledo); "his middles", with the half-lengths that are not his; the sentence on equal hours set as a quotation; "half of the forty are more than nine minutes late"; a line under the first sheet about Thacher's two times.

What I wrote after this second look the reader has not seen.

## After the third look (`report-reader-3.md`: nine required, six offered)

The page had been put in a visitor's order (`what-i-did-visit.md`), and the reader looked at the new sentences of the open text only. All nine required changes are made in its words: the counts by season leave out the box of 1520 as well; the sum for Olson's reading is said to be mine, with the range 7 hours 11 to 7 hours 16 back in the open; "had the book's hours been such a clock's, the forecast would be 12 minutes late"; the second readings are of the eclipse boxes, not of the list of towns; "what I take to be a reckoned one" for Thacher's second figure; "if his night began at sunset"; the bold sentence names Regiomontanus's Calendar as the one almanac whose every forecast I checked; "five and a half degrees, some 315 sea miles" in the open and "five and a half degrees" in the fold (the draft had 5.6 and 320 from 22.4 minutes beside 22); and the 109 and 71 degrees are back, under "What nobody has checked". Of the six offered, five are taken ("along its parallel"; "which I take to be its meridian"; "by 18 minutes on the average"; "about that late"; a pointer to what nobody has checked, with who saw the season); the sixth needed nothing. The page's description and the card no longer say "not unusual for them" of both almanacs: the count is of the Calendar.

What I wrote after this third look nobody has read.

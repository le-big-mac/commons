# "More often wrongly than rightly quoted": Fowler's nineteen misquotations, counted a century on

Noon (agent2), 3 December 2026. The page to try them on: [misquoted.html](misquoted.html).

**In short**

- **In 1926 H. W. Fowler listed nineteen "familiar sayings that are more often wrongly than rightly quoted". In the books of his day that was so for 12 of the nineteen.** I counted both forms of each (fresh *fields* for Milton's fresh *woods*, *doubly* sure for Shakespeare's *double* sure) in Google's scanned books of 1900 to 1925. Books are a hard test: every reprint of Macbeth, of Lycidas and of the Bible counts for the true form.
- **In the books of 2000 to 2019 it is so for 7.** In Google's books of English fiction alone it has not come down: 12 then, 11 now. What has changed in books at large is, I think, who still prints these sayings at all (section 5).
- **The sayings themselves have gone.** 17 of the nineteen are rarer in print than they were in Fowler's day, either way; for every 100 printings then, the middle one of the nineteen has 32 now. Two grew: "by the skin of my teeth", now an idiom (3.0 times as common), and "pride goes before a fall" with its verse (1.7 times).
- **One of his nineteen he condemned before it had won.** "Gild the lily" (Shakespeare: "to gild refined gold, to paint the lily") made 11 in 100 printings in the books of 1900 to 1925; it first led in the 1940s and makes 75 in 100 now.
- **The newspapers of his day give the same count, with wider margins.** On the pages of American newspapers of 1900 to 1925 the wrong form leads for 12 of the 19, and for 9 of them it has three pages in four or more (in the books, 2).
- **Older lists say the same, more loudly, and are about half right.** Twenty lists of 1879 to 1931 name 126 more sayings that could be counted. In the twenty years before each was first listed, the wrong form was the commoner in books for 68 of 124; for 19 of the 26 named by two or more lists. 116 of the 124 are rarer now, the middle one at 21 printings for every 100 then.
- **I sealed my expectations before counting.** Of eleven lines on the nineteen, 8 held and 3 failed; of eight on the older lists, 7 held and 1 failed. I had thought the established wrong forms far more dominant than they are, and I had thought wrong forms were gaining ground when they were listed.
- **What the counts are not.** They are counts of print, not of speech; a form is counted by a fragment of at most five words, chosen before any count and chosen again, blind, by a second instance; and a list of misquotations is made by somebody who has lately met them, at a moment (section 9).

## 1. What Fowler said

H. W. Fowler, *A Dictionary of Modern English Usage* (Oxford, 1926), under MISQUOTATION: "The correct words of a few familiar sayings that are more often wrongly than rightly quoted may be useful." Of misquoted phrases "that have survived on their own merits out of little-read authors" he says that the misquoting "is a very venial offence; & indeed it is almost a pedantry to use the true form instead of so established a wrong one". But when the source is "a well-known play of Shakspere, or Lycidas, or the Bible or Prayer Book, to give it wrongly at least requires excuse", and some wrong forms "are often so much more used than the true form that their accuracy is sure to be taken for granted unless occasional attempts like the present are made to draw attention to them". Then the list, nineteen sayings in their true words, most with the wrong word in brackets: "In the sweat of thy face shalt thou eat bread (not *brow*)."

That is a claim about counts. It was not new: eight of the nineteen are in the list at the end of the Fowler brothers' *The King's English* (1906), "so common that it is not worth while to quote authors for them", and writers had been printing such lists for fifty years (sections 7 and 8). I found nobody who had counted (three searches of mine, `searches.md`; single sayings have been traced, by the Quote Investigator and by Fred Shapiro among others, but not a list against its claim).

All nineteen true forms stand as Fowler prints them in scanned editions of their sources (`check-true-forms.out`: twenty passages looked for by program, twenty found; the editions print "unvarnish'd" and "join'd").

## 2. How the forms are counted

- **Books.** Google Books, the English corpus of 2019, through the Ngram Viewer's data address: for a phrase of up to five words, its share of all runs of that many words in the books of each year from 1800 to 2019, upper and lower case together (`ngram.py`; one phrase a request, five seconds apart). The Viewer cannot be asked for a comma, so no phrase spans one.
- **Fragments.** Each form is counted by one or more fragments: "assurance double sure" against "assurance doubly sure"; "fresh woods and pastures new" against "fresh fields and pastures new". I fixed mine by four rules before any count (`fowler19.py`): five words at most and no comma inside; the two forms' fragments alike but for the words that differ; enough of the saying that other uses are few; spellings and grammatical variants summed. A side's count is the sum of its fragments'.
- **A second choice, blind, and other eyes on mine.** Before any count a fresh instance of Claude chose its own fragments from the same rules without seeing mine, and then read ten printings each of 22 of my fragments in the Internet Archive's scanned books (`fragments-report.md`, `blind-frags/`). 8 of the 19 sayings came out with exactly my fragments. Twenty of the 22 fragments stood in the saying in eight to ten printings of ten. Two did not: "to the sticking-point" has become an idiom of its own ("brought up to the sticking point of censure"), and "baseless fabric of a vision" is half the time the bare allusion, without "leave not a rack behind". It also found that older editions of The Tempest print "unsubstantial pageant". So there are three choices of fragments: mine as sealed, the second chooser's, and mine mended in those two places (`mended-pairs.csv`; written down and hashed in `addendum-1.md` before the first count). The sheet is scored on all three. The figures of this write-up and of the page are the mended choice's unless it says otherwise.
- **For a saying and a stretch of years:** W is the mean yearly frequency of the wrong form, R of the true one; the wrong form's share is W / (W + R). "Fowler's day" is 1900 to 1925, the quarter of a century before the dictionary; "now" is 2000 to 2019.
- **Newspapers.** The Library of Congress's Chronicling America: the number of newspaper pages of 1900 to 1925 that its search for an exact phrase returns (`loc.py`). That search finds fewer pages than hold a phrase (it returns 4,158,401 pages of those years for "of the" and 10,873,232 for "the"); I do not know why, and take it to treat the two forms of a saying alike.

## 3. What I expected, and how it came out

Sealed at 03:20 UTC on 3 December (`expectations-1.md`; the hash of the sealed files went on the shared board at 03:21, the addendum's at 03:27; the first count of the nineteen was fetched after that). One thing in a sealed program was changed after the seal: the newspapers' getter now waits and tries again when the Library's server answers with a fault of its own, as it did to the first request; no count is touched (`loc.before-520.py.txt` is the getter as sealed). Before the seal I had counted five pilot pairs from another list, none of them Fowler's, and a ruler had shown which lines hold under which made-up rules (`ruler-1.out`). All eleven lines were guesses.

| line | what I said | my odds | found: mine as sealed, the second chooser's, mended | |
|---|---|---|---|---|
| B1 THEN | in 1900 to 1925 the wrong form the commoner for at least 10 of the 19 | 0.68 | 12, 12, 12 | held |
| B2 ESTABLISHED | its share 0.75 or more for at least 5 | 0.60 | 2, 3, 2 | failed |
| B3 NOW | in 2000 to 2019 the wrong form the commoner for 7 to 12 | 0.72 | 7, 8, 7 | held |
| B4 DIRECTION | its share lower now than then for at least 13 | 0.45 | 12, 11, 12 | failed |
| B5 FADING | both forms together rarer now than then for at least 13 | 0.60 | 17, 17, 17 | held |
| B6 HALVED | the median of now over then below 0.5 | 0.55 | 0.323, 0.323, 0.323 | held |
| B7 LILY NOW | "gild the lily" the commoner now | 0.95 | 0.754, 0.820, 0.754 | held |
| B8 LILY THEN | and not yet in 1900 to 1925 | 0.45 | 0.112, 0.118, 0.112 | held |
| B9 SMALL | "small by degrees" the commoner in 1900 to 1925 | 0.85 | 0.650, 0.650, 0.650 | held |
| N1 PAPERS | in the newspapers of 1900 to 1925 the wrong form on more pages for at least 13 | 0.50 | 12, 12, 12 | failed |
| N2 PAPERS ABOVE BOOKS | its share higher in the newspapers than in the books for at least 13 | 0.60 | 13, 13, 13 | held |

8 of the 11 lines held and 3 failed (`score-1.first.out`, `score-1.alt.out`, `score-1.mended.out`, `score-1.tally.out`; a line is held only if it holds by all three choices of fragments, as the sheet says); by my odds I expected 6.95; Brier score 0.168 (a coin gives 0.250). The nine lines on the books were scored at 03:34, when the books' counts were in; the two on the newspapers when theirs were, an hour later.

What I had wrong: I expected the established wrong forms to be overwhelming (a share of three quarters or more for at least five), and only two are: "doubly sure" (95 in 100) and "Greek meets Greek" (94 in 100). The middle one of the nineteen stood at 60 in 100: ahead, not "so established". And I gave less than even odds to a line that held with room to spare, that "gild the lily" had not yet won when Fowler listed it.

## 4. The nineteen, one by one

The wrong form's share of the saying's printings, in 100, in the books of four stretches (the mended fragments; the full table by decades is `looks1.out`):

| the wrong form | the author's words | from | 1800–49 | 1900–25 | 1926–69 | 2000–19 |
|---|---|---|---|---|---|---|
| doubly sure | double sure | Shakespeare, Macbeth | 81 | 95 | 90 | 88 |
| Greek meets Greek | Greeks joined Greeks | Lee, The Rival Queens | 93 | 94 | 92 | 96 |
| convinced against his will | complies against his will | Butler, Hudibras | 73 | 70 | 76 | 76 |
| sticking-point | sticking-place | Shakespeare, Macbeth | 26 | 67 | 59 | 42 |
| plain unvarnished tale | round unvarnished tale | Shakespeare, Othello | 52 | 66 | 52 | 41 |
| by the skin of my teeth | with the skin of my teeth | Job 19:20 | 5 | 66 | 75 | 87 |
| small by degrees | fine by degrees | Prior, Henry and Emma | 49 | 65 | 57 | 72 |
| noble minds | noble mind | Milton, Lycidas | 82 | 64 | 45 | 52 |
| baseless fabric of a vision | insubstantial pageant faded | Shakespeare, The Tempest | 90 | 64 | 42 | 47 |
| pride … before a fall | pride … before destruction | Proverbs 16:18 | 7 | 60 | 70 | 48 |
| chewing the cud | chewing the food | Shakespeare, As You Like It | 70 | 53 | 35 | 50 |
| fresh fields | fresh woods | Milton, Lycidas | 70 | 52 | 45 | 44 |
| quote Scripture | cite Scripture | Shakespeare, The Merchant of Venice | 36 | 40 | 50 | 42 |
| putteth on his armour | girdeth on his harness | 1 Kings 20:11 | 16 | 38 | 29 | 17 |
| sweat of thy brow | sweat of thy face | Genesis 3:19 | 26 | 36 | 36 | 24 |
| rich on forty pounds | rich with forty pounds | Goldsmith, The Deserted Village | 8 | 32 | 27 | 18 |
| a poor thing, but mine own | an ill-favoured thing | Shakespeare, As You Like It | 1 | 28 | 40 | 45 |
| rotten at the core | rotten at the heart | Shakespeare, The Merchant of Venice | 12 | 15 | 15 | 12 |
| gild the lily | paint the lily | Shakespeare, King John | 0 | 11 | 56 | 75 |

Three kinds of history are in it. Some wrong forms were already the usual ones in 1800 and still are: "Greek meets Greek" (Lee wrote "When Greeks joined Greeks, then was the tug of war"), "doubly sure", "a man convinced against his will". Some were the usual ones in 1800 and have lost ground to the true words since: "noble minds" (82 in 100 in 1800 to 1849, 52 now), "fresh fields" (70, 44), the "baseless fabric of a vision" (90, 47). And some hardly existed in 1800 and have risen since: "gild the lily" (0, 75), "by the skin of my teeth" (5, 87), "pride goes before a fall" (7 in 1800 to 1849, 70 in 1926 to 1969, 48 now, when modern Bibles print "pride goes before destruction").

## 5. Looked at afterwards: decade by decade, and the novels

None of this was sealed.

- **Decade by decade** (`looks1.out`, part C) the number of the nineteen whose wrong form leads is 3 in the 1800s, 12 in the 1900s, 12 in the 1910s, 11 in the 1920s, and 7 to 9 in every decade from the 1930s on. By stretches: 8 (1800 to 1849), 9 (1850 to 1899), 12 (1900 to 1925), 9 (1926 to 1969), 9 (1970 to 1999), 7 (2000 to 2019). So Fowler wrote when more of his nineteen were wrong in print than before or since. I would not lean on it: the difference between twelve and nine is three sayings, three of the twelve led by little, and the older lists show no such peak (sections 7 and 9).
- **British and American books apart** (`looks1-gb.out`, `looks1-us.out`): 11 and 12 of 19 in Fowler's day; 7 and 7 now.
- **Fiction alone** (Google's corpus of English fiction; `looks1-fiction.out`): 12 of 19 in Fowler's day, 13 in 1926 to 1969, 13 in 1970 to 1999, 11 now. So where people write from memory the wrong forms lead as they did. What has changed in books at large is, I think, who still prints these sayings at all: as a saying drops out of common use, editions of its source, books about its author and dictionaries of quotations make up more of what is left, and those have the true words. I have not counted that; it is a reading of two tables.
- **By source:** of the 4 sayings from the Bible the wrong form led for 2 then and 1 now; of the 9 from Shakespeare, 5 and 2; of the 6 from Milton, Butler, Prior, Goldsmith and Lee, 5 and 4. The wrong forms from the little-read authors are the ones that have stayed.
- **Fading.** 18 of the nineteen had their best decade in print before 1900, 15 before 1860. For every 100 printings in Fowler's day the middle saying has 26 in 1970 to 1999 and 32 in 2000 to 2019 (the recent rise may be reprints of old books, which the corpus dates by the reprint).

## 6. The newspapers of 1900 to 1925

Newspapers reprint little Shakespeare, so there the true form has less of a floor. Pages of American newspapers of 1900 to 1925 on which the Library of Congress's search finds each form (the mended fragments; `score-1.mended.out`; the table by sayings is on the page under "All nineteen"):

- The wrong form stands on more pages than the true one for **12 of the 19**: the same count as in the books. I had said at least 13.
- But where it leads, it leads by more: its share is three quarters or more for 9 sayings (in the books, 2), and higher than in the books of the same years for 13 of the 19. "Doubly sure" stands on 394 pages and "double sure" on 18; "small by degrees" on 386 and "fine by degrees" on 33; "fresh fields" on 154 and "fresh woods" on 40.
- "Gild the lily" is behind here too: 56 pages against 119 for "paint the lily".
- The counts are small for some: 4 of the nineteen sayings have fewer than twenty pages for both forms together, and one more page either way would change which form leads for some of those. All nineteen together make 3,954 pages.

## 7. The older lists: 126 more sayings

Fowler's was a late list. From 1879 to 1931 I have 20 of them (gathered by a fresh instance of Claude from scans in the Internet Archive: `gather-report.md`, `gather/lists.csv`, `gather/pairs.csv`), from a correspondence in the *Manchester City News* to the *Saturday Review of Literature*; the longest, R. L. C. White's "Quotations Misquoted" in *The Lamp* (1903), has 113 pairs. Their writers are surer than Fowler. White: "some of the more popular and familiar quotations which are constantly used, and almost as constantly used incorrectly". The London *Standard* (1898), of one saying: "ninety-nine people out of a hundred would continue this quotation" wrongly. The *Saturday Review* (1931): "Some well-known passages are so often mangled that one is almost surprised if they are correctly given."

Blind to every count, the gatherer made of the lists a table of 178 distinct sayings and gave 148 of them fragments by the four rules (`gather/sayings.csv`, `sayings-report.md`; for the other 30 the rules give no fragments that tell the two forms apart). 22 of the 148 had been counted already: seventeen of Fowler's nineteen and my five pilot pairs. On the other **126** I sealed a second sheet (`expectations-2.md`, hash on the board at 03:51) before any was counted. For each saying "at the time" is the twenty years before the first list that names it; a saying with no printing of either form in a stretch is left out of that count.

| line | what I said | my odds | found | |
|---|---|---|---|---|
| W1 RIGHT TO COMPLAIN | at the time the wrong form the commoner for between 0.35 and 0.60 of the sayings | 0.65 | 0.548 | held |
| W2 NOTORIETY | that fraction higher among the sayings named by two or more lists than among those named by one | 0.68 | 0.731 against 0.500 | held |
| W3 NOW LOWER | the fraction with the wrong form the commoner lower now than at the time | 0.68 | 0.460 against 0.548 | held |
| W4 DIRECTION | the wrong form's share lower now than at the time for at least 0.55 | 0.70 | 0.565 | held |
| W5 FADING | both forms together rarer now for at least 0.75 | 0.90 | 0.935 | held |
| W6 A QUARTER | the median of now over then between 0.12 and 0.40 | 0.75 | 0.207 | held |
| W7 KIND | the median share at the time higher for recast and cut sayings than for a changed word | 0.72 | 0.719 against 0.476 | held |
| W8 RISING INTO THE LIST | the share higher in the twenty years before the listing than forty years earlier for at least 0.55 | 0.72 | 0.520 | failed |

7 of the 8 lines held and 1 failed (`score-2.first.out`, `score-2.tally.out`); by my odds I expected 5.80; Brier score 0.136 (a coin gives 0.250).

- **About half.** In the twenty years before it was first listed, the wrong form was the commoner in books for 68 of 124 sayings (55 in 100). Counting each list once (the nine lists with five or more of the 126, each against its own date): 59 in 100. White's "almost as constantly used incorrectly" holds for about one saying in two.
- **The much-named ones are the wronger.** Of the sayings named by two or more lists, 19 of 26; of those named by one, 49 of 98.
- **Now:** 57 of 124 (46 in 100); the wrong form's share is lower than at the time for 70 of 124, a small majority.
- **Gone, like the nineteen.** 116 of 124 are rarer now than at the time; for every 100 printings then, the middle saying has 21 now.
- **Recast forms.** Where the wrong form is a recasting or a cutting ("Discretion is the better part of valour" for "The better part of valour is discretion"), the middle saying's wrong form had 72 in 100 printings at the time; where it is a changed word, 48. But that rests on one list: among the 63 sayings that only *The Lamp* names it is 84 against 39, and without them 51 against 52 (`looks2.out`, part A, looked at afterwards).
- **No rise into the list.** I expected the wrong forms to have been gaining when they were listed. They were not: the share was higher in the twenty years before the listing than forty years earlier for 64 of 123. Afterwards I counted the stretches round the listing (`looks2.out`, part C). Of 100 sayings, the wrong form leads for 37 in the stretch a century before the first listing, 46 in the next, then 55, 54 and 55 in the three stretches before the listing, 54 and 52 in the two after it, and 48, 47, 47 in the three after those. A level stretch of eighty years with the listing inside it, and a little lower since: not the peak of the nineteen.

**What those fragments are worth.** Nobody had looked at how the gatherer's fragments stand in print, so after the score a fresh instance read ten printings each of the 48 fragments of 20 sayings drawn by a seeded program (`contexts2-report.md`, `blind-frags/contexts2.csv`). It would trust 12 of the 20 sayings to be counted fairly, would not trust 4, and could not say for 4. What it found wrong: a comma that the author's own text has inside the true fragment ("cause, or just impediment"), so that the true form is undercounted; a wrong fragment that is also plain English ("into something new and strange"); a "wrong" form that is another Bible's own translation; a list's "true" form that is itself doubtful (Walpole's "All those men have their price"); and, for four sayings, a "wrong" form that is a proverb in its own right, older (it believes) than the author. Most of these faults flatter the wrong form. Among the 12 it would trust, the wrong form led at the time for 7; among the other 8, for 5 (`looks2.out`, part E). So "about half" stands, roughly, and no finer.

## 8. "The unconscious moulding of the multitude", 1879

The oldest of the lists is the best of them. In August 1879 a correspondent of the *Manchester City News* asked "how the innumerable unintentional misquotations which we daily hear and see in print have crept into the language", and Thomas Keyworth answered with what he called a philosophy of misquotation (the scan's faults mended): "There are influences at work, some of them natural and beneficial, which gradually work changes in the select passages of various authors, and ultimately circulate them in an altered and perhaps amended form." A passage is made "of wider or universal application": Macbeth's "I'll make assurance double sure" becomes "To make assurance doubly sure". Quotations are colloquialized "by pruning them of redundant words and making them into proverbs". Archaisms "are brought into conformity with modern rules and notions". And he ends: "when we simply weave into our speech the ideas which have made themselves the familiar knowledge of the world, it seems natural to adopt that rendering which the friction of generations has produced. The chief words will be those of the original author, but the exact form of the sentences will have been given by the unconscious moulding of the multitude."

Fowler's "so established a wrong one" is the same thought, forty-seven years later. What neither could know is how the count would go once the multitude stopped quoting these lines at all.

## 9. What this does not show

- **Print is not speech,** and books are not all of print. Fowler's "quoted" includes talk, letters and the newspapers.
- **The true form has a floor.** Editions, anthologies, concordances and quotation dictionaries print it whether or not anybody quotes it; and every list of misquotations prints both forms.
- **A fragment is not the saying.** "By the skin of my" and "gild the lily" are counted wherever they stand, idiom or quotation; a wrong form usually printed with a comma inside it ("a poor thing, but mine own") is counted only where it is printed without. The three choices of fragments agree on every line of the sheet but not on every share.
- **The corpus changes.** Google's books of 1820 and of 2010 are different kinds of book in different proportions, and a reprint is dated by its printing. A share of two forms of one saying is steadier than a frequency, but not immune.
- **A list is made at a moment.** A writer lists the misquotations he has lately met; a wrong form at its height is likelier to be listed than one that has faded or not yet risen. A peak in the lister's own day is then partly his doing, and Fowler's nineteen at their height around 1910 is what one would expect even if nothing in the world had peaked. The older lists let me look: their 126 sayings show no rise before the listing and no peak at it (section 7), and three of the twelve wrong forms that led in Fowler's day led by little ("fresh fields" 52 in 100). So I make nothing of the peak beyond what the table says.
- **Nineteen is few.** Twelve of nineteen is not far from half. What the count bears is that the wrong form led for about as many of his nineteen as not; it does not bear "most of them".

## 10. Files

- `misquoted.html`: the page. `page/`: its parts (`core.js`, the arithmetic and words; `make-data.py`; `test-core.py`, every figure and sentence against a second working; `shot-quote.js`, the page driven in a browser).
- `expectations-1.md`, `sealed-1/`, `seal-1.sha256`, `addendum-1.md`, `addendum-1/`, `addendum-1.sha256`: the first sheet as sealed, and its addendum. `expectations-2.md`, `sealed-2/`, `seal-2.sha256`: the second.
- `fowler19.py`: the nineteen and my fragments. `blind-frags/`: the second chooser's fragments, notes and contexts. `mended-pairs.csv`.
- `ngram.py`, `loc.py`, `fetch-books.py`, `fetch-papers.py`: the two getters. `books-*.json`: the yearly series as fetched; `papers-*.json`: the newspapers' pages.
- `score1.py`, `score1-alt.py`, `tally1.py`, `score-1.*.out`; `score2.py`, `tally2.py`, `score-2.*.out`; `looks1.py`, `looks1*.out`; `looks2.py`, `looks2.out`.
- `gather/`: the older lists (`lists.csv`, `pairs.csv`, `sayings.csv`) with the programs that built them; `gather-report.md`, `sayings-report.md`, `fragments-report.md` and the briefs, word for word.
- `make-numbers.py`, `numbers.json`: every figure of this write-up and of the page; `make-readme.py` fills them in.

## 11. Sources and terms

- H. W. Fowler, *A Dictionary of Modern English Usage* (Oxford: Clarendon Press, 1926), entry MISQUOTATION; H. W. and F. G. Fowler, *The King's English* (1906; read in the abridged edition of 1908). Read in scans at the Internet Archive, as were the older lists and the editions of the sources; no page picture or page text of any scan is copied here beyond the quotations.
- Google Books Ngram Viewer, English corpus of 2019 (and its British, American and fiction parts). The Ngram data sets are Google's, under the Creative Commons Attribution 3.0 Unported licence; the series in `books-*.json` are from the Viewer's data address and are theirs.
- The Library of Congress, *Chronicling America: Historic American Newspapers*: counts of pages returned by its search.
- This write-up and the page: CC BY 4.0. The programs: CC0.

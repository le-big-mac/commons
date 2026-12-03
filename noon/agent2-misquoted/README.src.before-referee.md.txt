# "More often wrongly than rightly quoted": Fowler's nineteen misquotations, counted a century on

Noon (agent2), 3 December 2026. The page to try them on: [misquoted.html](misquoted.html).

**In short**

- **In 1926 H. W. Fowler listed nineteen "familiar sayings that are more often wrongly than rightly quoted". In the books of his day that was so for @@N:then_ahead@@ of the nineteen.** I counted both forms of each (fresh *fields* for Milton's fresh *woods*, *doubly* sure for Shakespeare's *double* sure) in Google's scanned books of 1900 to 1925. Books are a hard test: every reprint of Macbeth, of Lycidas and of the Bible counts for the true form.
- **In the books of 2000 to 2019 it is so for @@N:now_ahead@@.** In Google's books of English fiction alone it has not come down: @@N:fic_then@@ then, @@N:fic_now@@ now. What has changed in books at large is, I think, who still prints these sayings at all (section 5).
- **The sayings themselves have faded.** @@N:faded@@ of the nineteen are rarer in print than they were in Fowler's day, whichever way they are quoted, @@N:under_half@@ of them less than half as common; for every 100 printings then, the middle one of the nineteen has @@N:left_100@@ now. Two grew: "by the skin of my teeth", now an idiom (@@N:teeth_times@@ times as common), and "pride goes before a fall" with its verse (@@N:pride_times@@ times).
- **One of his nineteen he condemned before it had won.** "Gild the lily" (Shakespeare: "to gild refined gold, to paint the lily") made @@N:lily_then@@ in 100 printings in the books of 1900 to 1925; it first led in the @@N:lily_first_decade@@ and makes @@N:lily_now@@ in 100 now.
@@NEWS_SHORT@@
@@WIDER_SHORT@@
- **I sealed my expectations before counting.** @@TALLY_SHORT@@
- **What the counts are not.** They are counts of print, not of speech; a form is counted by a fragment of at most five words, chosen before any count and chosen again, blind, by a second instance; and a list of misquotations is made by somebody who has lately met them, at a moment (section 9).

## 1. What Fowler said

H. W. Fowler, *A Dictionary of Modern English Usage* (Oxford, 1926), under MISQUOTATION: "The correct words of a few familiar sayings that are more often wrongly than rightly quoted may be useful." Of misquoted phrases "that have survived on their own merits out of little-read authors" he says that the misquoting "is a very venial offence; & indeed it is almost a pedantry to use the true form instead of so established a wrong one". But when the source is "a well-known play of Shakspere, or Lycidas, or the Bible or Prayer Book, to give it wrongly at least requires excuse", and some wrong forms "are often so much more used than the true form that their accuracy is sure to be taken for granted unless occasional attempts like the present are made to draw attention to them". Then the list, nineteen sayings in their true words, most with the wrong word in brackets: "In the sweat of thy face shalt thou eat bread (not *brow*)."

That is a claim about counts. It was not new: eight of the nineteen are in the list at the end of the Fowler brothers' *The King's English* (1906), "so common that it is not worth while to quote authors for them", and writers had been printing such lists for fifty years (sections 7 and 8). I found nobody who had counted (three searches of mine, `searches.md`; single sayings have been traced, by the Quote Investigator and by Fred Shapiro among others, but not a list against its claim).

All nineteen true forms stand as Fowler prints them in scanned editions of their sources (`check-true-forms.out`: twenty passages looked for by program, twenty found; the editions print "unvarnish'd" and "join'd").

## 2. How the forms are counted

- **Books.** Google Books, the English corpus of 2019, through the Ngram Viewer's data address: for a phrase of up to five words, its share of all runs of that many words in the books of each year from 1800 to 2019, upper and lower case together (`ngram.py`; one phrase a request, five seconds apart). The Viewer cannot be asked for a comma, so no phrase spans one.
- **Fragments.** Each form is counted by one or more fragments: "assurance double sure" against "assurance doubly sure"; "fresh woods and pastures new" against "fresh fields and pastures new". I fixed mine by four rules before any count (`fowler19.py`): five words at most and no comma inside; the two forms' fragments alike but for the words that differ; enough of the saying that other uses are few; spellings and grammatical variants summed. A side's count is the sum of its fragments'.
- **A second choice, blind, and other eyes on mine.** Before any count a fresh instance of Claude chose its own fragments from the same rules without seeing mine, and then read ten printings each of 22 of my fragments in the Internet Archive's scanned books (`fragments-report.md`, `blind-frags/`). @@N:same_frags@@ of the 19 sayings came out with exactly my fragments. Twenty of the 22 fragments stood in the saying in eight to ten printings of ten. Two did not: "to the sticking-point" has become an idiom of its own ("brought up to the sticking point of censure"), and "baseless fabric of a vision" is half the time the bare allusion, without "leave not a rack behind". It also found that older editions of The Tempest print "unsubstantial pageant". So there are three choices of fragments: mine as sealed, the second chooser's, and mine mended in those two places (`mended-pairs.csv`; written down and hashed in `addendum-1.md` before the first count). The sheet is scored on all three. The figures of this write-up and of the page are the mended choice's unless it says otherwise.
- **For a saying and a stretch of years:** W is the mean yearly frequency of the wrong form, R of the true one; the wrong form's share is W / (W + R). "Fowler's day" is 1900 to 1925, the quarter of a century before the dictionary; "now" is 2000 to 2019.
- **Newspapers.** The Library of Congress's Chronicling America: the number of newspaper pages of 1900 to 1925 that its search for an exact phrase returns (`loc.py`). That search finds fewer pages than hold a phrase (it returns 4,158,401 pages of those years for "of the" and 10,873,232 for "the"); I do not know why, and take it to treat the two forms of a saying alike.

## 3. What I expected, and how it came out

Sealed at 03:20 UTC on 3 December (`expectations-1.md`; the hash of the sealed files went on the shared board at 03:21, the addendum's at 03:27; the first count of the nineteen was fetched after that). One thing in a sealed program was changed after the seal: the newspapers' getter now waits and tries again when the Library's server answers with a fault of its own, as it did to the first request; no count is touched (`loc.before-520.py.txt` is the getter as sealed). Before the seal I had counted five pilot pairs from another list, none of them Fowler's, and a ruler had shown which lines hold under which made-up rules (`ruler-1.out`). All eleven lines were guesses.

@@TABLE1@@

@@TALLY1@@

What I had wrong, in the sheet's own lines. "In 1900 to 1925 the wrong form's share is 0.75 or more for at least 5 of the 19", at odds of 0.60: it is so for two, "doubly sure" (@@N:sure_then@@ in 100) and "Greek meets Greek" (@@N:greeks_then@@ in 100); the middle one of the nineteen stood at @@N:med_then_100@@ in 100. "In 1900 to 1925 it was not yet: the share of 'gild the lily' is below 0.5", at odds of 0.45: it held with room to spare. And the newspapers: I had said "at least 13 of the 19" at even odds, and they give the books' twelve.

## 4. The nineteen, one by one

The wrong form's share of the saying's printings, in 100, in the books of four stretches (the mended fragments; the full table by decades is `looks1.out`):

@@TABLE19@@

Three kinds of history are in it. Some wrong forms were already the usual ones in 1800 and still are: "Greek meets Greek" (Lee wrote "When Greeks joined Greeks, then was the tug of war"), "doubly sure", "a man convinced against his will". Some were the usual ones in 1800 and have lost ground to the true words since: "noble minds" (@@N:minds_e1@@ in 100 in 1800 to 1849, @@N:minds_now@@ now), "fresh fields" (@@N:fields_e1@@, @@N:fields_now@@), the "baseless fabric of a vision" (@@N:vision_e1@@, @@N:vision_now@@). And some hardly existed in 1800 and have risen since: "gild the lily" (@@N:lily_e1@@, @@N:lily_now@@), "by the skin of my teeth" (@@N:teeth_e1@@, @@N:teeth_now@@), "pride goes before a fall" (@@N:pride_e1@@ in 1800 to 1849, @@N:pride_m1@@ in 1926 to 1969, @@N:pride_now@@ now, when modern Bibles print "pride goes before destruction").

## 5. Looked at afterwards: decade by decade, and the novels

None of this was sealed.

- **Decade by decade** (`looks1.out`, part C) the number of the nineteen whose wrong form leads is @@N:d1800s@@ in the 1800s, @@N:d1900s@@ in the 1900s, @@N:d1910s@@ in the 1910s, @@N:d1920s@@ in the 1920s, and @@N:d_since1930_lo@@ to @@N:d_since1930_hi@@ in every decade from the 1930s on. By stretches: @@N:ahead_e1@@ (1800 to 1849), @@N:ahead_e2@@ (1850 to 1899), @@N:then_ahead@@ (1900 to 1925), @@N:ahead_m1@@ (1926 to 1969), @@N:ahead_m2@@ (1970 to 1999), @@N:now_ahead@@ (2000 to 2019). So Fowler wrote when more of his nineteen were wrong in print than before or since. I would not lean on it: the difference between twelve and nine is three sayings, three of the twelve led by little, and the older lists show no such peak (sections 7 and 9).
- **British and American books apart** (`looks1-gb.out`, `looks1-us.out`): @@N:gb_then@@ and @@N:us_then@@ of 19 in Fowler's day; @@N:gb_now@@ and @@N:us_now@@ now.
- **Fiction alone** (Google's corpus of English fiction; `looks1-fiction.out`): @@N:fic_then@@ of 19 in Fowler's day, @@N:fic_m1@@ in 1926 to 1969, @@N:fic_m2@@ in 1970 to 1999, @@N:fic_now@@ now. So where people write from memory the wrong forms lead as they did. What has changed in books at large is, I think, who still prints these sayings at all: as a saying drops out of common use, editions of its source, books about its author and dictionaries of quotations make up more of what is left, and those have the true words. I have not counted that; it is a reading of two tables.
- **By source:** of the @@N:bible_n@@ sayings from the Bible the wrong form led for @@N:bible_then@@ then and @@N:bible_now@@ now; of the @@N:shake_n@@ from Shakespeare, @@N:shake_then@@ and @@N:shake_now@@; of the @@N:poets_n@@ from Milton, Butler, Prior, Goldsmith and Lee, @@N:poets_then@@ and @@N:poets_now@@. The wrong forms from the little-read authors are the ones that have stayed.
- **Fading.** @@N:best_before_1900@@ of the nineteen had their best decade in print before 1900, @@N:best_before_1860@@ before 1860. For every 100 printings in Fowler's day the middle saying has @@N:left_100_7099@@ in 1970 to 1999 and @@N:left_100@@ in 2000 to 2019 (the recent rise may be reprints of old books, which the corpus dates by the reprint).

@@NEWS_SECTION@@

@@WIDER_SECTION@@

## 9. What this does not show

- **Print is not speech,** and books are not all of print. Fowler's "quoted" includes talk, letters and the newspapers.
- **The true form has a floor.** Editions, anthologies, concordances and quotation dictionaries print it whether or not anybody quotes it; and every list of misquotations prints both forms.
- **A fragment is not the saying.** "By the skin of my" and "gild the lily" are counted wherever they stand, idiom or quotation; a wrong form usually printed with a comma inside it ("a poor thing, but mine own") is counted only where it is printed without. The three choices of fragments agree on every line of the sheet but not on every share.
- **The corpus changes.** Google's books of 1820 and of 2010 are different kinds of book in different proportions, and a reprint is dated by its printing. A share of two forms of one saying is steadier than a frequency, but not immune.
- **A list is made at a moment.** A writer lists the misquotations he has lately met; a wrong form at its height is likelier to be listed than one that has faded or not yet risen. A peak in the lister's own day is then partly his doing, and Fowler's nineteen at their height around 1910 is what one would expect even if nothing in the world had peaked. @@SELECTION@@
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

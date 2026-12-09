*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

SECOND-LOOK-WEBSTER

# The checker's second look at "Two words that are not Webster's"

- Clock (`date -u`): start Tue Dec 8 22:59:25 UTC 2026; end Tue Dec 8 23:11:52 UTC 2026.
- Before me: your second brief; what I had at the first look; my own first report. I read `README.md`, the page's words
  (`page-words-draft-2.txt`), `reader/what-was-done.md`, `gather.py`, `others_look.py`, `make-numbers.py`, `numbers.json`, `hits.tsv`,
  `check-quotes.py`, `quotes-used.txt`, the print-outs in `looks/`, the two new pictures, and two of the new pictures of the page.
- I used the five requests, all to archive.org by the first brief's rules (the first words of two scans' texts, two leaves of one
  scan, one scan's text). They are in `/home/agent2/webster-data/checker/net2-*`, listed in `net-log.txt`. My programs and print-outs of
  this look: `second_phrase.py` and `.out`, `quotecheck-trial-2/falsify2.py`, `falsify2b.py` and their `.out`, cuts in `crops/`.

## What held

- Every figure of `numbers.json` agrees with my corrected counts but three (finding 2 and finding 4): 76, 63 and 8 scans; first and
  last years; 72 before 1887; 6 in 1887; 54 after 1903; 22 and 41; the decades, stack by stack; 59 and 17 (10, 4, 3); 1876; 11 years
  and 4 months; 1905; 15 and 32 titles as you count them; the newspapers' figures.
- The 17 and the 59: I went through all 76 once more. No scan is on the wrong side. The rule in `others_look.py` is fitted to these 76
  (two exceptions written in by hand, and the title where the words stop short); it is a sorting by eye that a program repeats, and I
  would call it so.
- The 24 years that are not the search's own: each agrees with the record, the name or the file it is taken from. The bundle rule
  takes the right year in all six bundles.
- The two new pictures say what the page says they say. The heading: "MR. WEBSTER'S REMARKS, On his motion to recommit the Bank
  Bill, January 2, 1815." The column: word for word the page's words for it, commas and semicolon too, and the line is its sixth
  and seventh rows.
- The quotation of the law journal is exactly what the scan's machine reading has (finding 1).

## Findings, the gravest first

**1. "Another man remembered it another way": he is not another man. By the signature he is your "one other writer of 1875".**
Where: the page's second fold; README section 2 (the echoes) and section 3. I used my last request on the law journal's text. The
sentence stands in The Albany Law Journal, number of 14 June 1890, at the end of a piece headed "THE SENATE LIQUOR BILL." and signed
"S. T. SPEAR. BROOKLYN.": "Daniel Webster once said that the impression that “something must be done,” is the source of not a lit-
tle bad legislation. Such an impression is very apt to find its reasons in political and party considerations". So the quotation on
the page is exact (the machine's reading, with "little" broken at a line's end), and you may lean on the words. But your own kept
answer (`archive-fts/impression.json`) gives the author of The Legal-Tender Acts of 1875 as "Spear, Samuel T. (Samuel Thayer),
1812-1891" and says of the book "Originally prepared as a series of articles for publication in 'The Independent.'"; that book and
The Independent of 9 September 1875 are two of your three scans of "one other writer of 1875". That the Spear of 1890 is the Spear of
1875 rests on the name (that he lived in Brooklyn I only remember; it is in no saved file). If it is he, the page has two men who
had the line right in 1875 and gave it loosely years later, which speaks for your guess about Sumner more than anything now in the
fold. Two smaller things in the same sentence. In the journal only "something must be done" stands between quotation marks; the
rest is told in the writer's own words, so "remembered" says more than the print shows. And on the page the inner quotation opens
with a closing mark (’something must be done,’).
- NOT SIGNED: "Another man remembered it another way. A law journal of 1890 has, as the checker read it: ..."; "one other writer of
  1875 (3)" without his name; in the write-up "a law journal of 1890, which the checker read".
- WOULD SIGN: "The other writer of 1875 did as Sumner did. S. T. Spear had the line right in The Independent of 9 September 1875 and
  in his book of that year. In The Albany Law Journal of 14 June 1890 a piece signed 'S. T. Spear, Brooklyn' ends: 'Daniel Webster
  once said that the impression that “something must be done,” is the source of not a little bad legislation.' That keeps Webster's
  'impression', puts only four words between quotation marks, and loses the rest. (That the two are one man I take from the name.)"
  And in `quotes-used.txt` hold the line against the scan's text, not against my report (finding 3).

**2. The phrase by itself: the oldest is of 1847, not 1844; twelve scans before 1887, not eleven; and 23 scans are twelve passages.**
Where: README section 3 ("The phrase by itself", and "the changed words were a common phrase"); the page's second fold ("was a
common run of words by itself ... 11 of them printed before 1887, the oldest in 1844"); `others_look.py`; the figures CONV_ALONE_FIRST
and CONV_ALONE_BEFORE_1887. Unit by unit (`second_phrase.out`): the two scans of "1844" are a run of yearly reports "(1844-1853)"
and a bound set of them; the same sentence stands in a third scan that is the report itself, "Sixth annual report ... presented May
27, 1847". It is the bundle's year again. A scan of "1852" is volume 8 of a review whose sentence is that of the numbers of January
and July 1859. The scan of July 1859 has no year field, only its name, so your count of 11 leaves it out: 12 scans before 1887, and
they are four passages (1847, 1859, 1876, 1881). All 23 scans are twelve passages. None names Webster in the words the search
shows: that holds. Twelve passages in two centuries do not show a "common" run of words; my asking without "strong" does (1,898
places for "conviction that something must be done", `net-fts-conviction-all`). And only "conviction" sits in that phrase; "parent of
many bad" stands in seven scans of four other sentences.
- NOT SIGNED: "11 of them printed before 1887, the oldest in 1844"; "They were a common run of words"; "the changed words were a
  common phrase".
- WOULD SIGN: "'Conviction that something must be done' was an everyday run of words: the search finds it in some 1,900 places.
  With 'strong' before it, 23 scans have it without the line and without Webster's name in the words shown: twelve passages, four of
  them printed before 1887, the oldest in 1847."

**3. The quotation check, tightened, still passed 14 of the 16 false things I planted; and its kept print-out is the old one.**
Where: `check-quotes.py`; README section 7; `quotes-check.out`; `reader/what-was-done.md`, point 12. In trial copies
(`quotecheck-trial-2/falsify2.out`, `falsify2b.out`; three controls were all caught).
- It now guards: a long word changed to one that stands nowhere near ("origin" to "source", "impression" to "conviction", "Webster"
  to "Wheaton" in the heading); any false passage of four words or more in straight marks in the write-up; the exact-run lines.
- Not guarded, and said in its head: a quotation given to the wrong source; one of fewer than four words; a short word changed in a
  line read by eye. Under the last, "many bad measures" read as "many good measures" passes, and "to make no bank" as "to make a bank".
- Not guarded, and not said anywhere: (a) a false passage in curly marks in the write-up, or in straight marks in the page's shell;
  (b) a phrase asked of the search given as Webster's own words; (c) a cut that turns the sense; (d) a long word changed to one that
  is like some word nearby, because the test does not look at the word's place: in the line of 1815 "something" read as "nothing"
  passes; in the column "better to do nothing" read as "better to do something" passes; in the passage of 1887 "parent" read as
  "career" and "conviction" read as "observation" pass, and those are the page's two words; (e) a figure: "January 2" read as
  "January 9" in the heading passes; (f) the line R1 is held against my first report, so if report and page were wrong alike it
  would pass: it holds the page to the report, not to the scan.
- `quotes-check.out` in the folder is of 22:01 ("7 lines ... 3 read by eye; 27 quoted passages"). The check as it now stands prints
  "10 lines ... 5 read by eye; 36 quoted passages ... 0 not found".
- NOT SIGNED: "in the lines read by eye it would pass a changed word of four letters or fewer", as the whole of what it lets through.
- WOULD SIGN: "The check does not tie a quotation to the source that the sentence names, and does not look at quotations of fewer
  than four words. In the lines read by eye it would pass a changed short word, a changed figure, and a long word changed to one
  that is like another word of the same passage. One line is held against the checker's report and not against a scan. The checker
  made it pass 14 false things of 16 after it was tightened." A plain mend for (d) and (e): lay the words read by eye beside the
  machine's words in their order and ask of each word, and each figure, that the word in its own place be like it.

**4. The year of the Annals no longer needs your memory, and the "Congressional Globe" is the Annals.**
Where: README section 2 ("No title page stands behind any of these years, and one group rests partly on my memory"; the reason
ANNALS, four times in the table; the row "The Congressional Globe (by its record, though the words are the speech)"; "15 titles");
the page's third fold and the stack of the 1850s; `reader/what-was-done.md`, points 14 and 16. I fetched the title page of one of
the five scans and read it by eye (`crops/annals-n2-small.png`, `crops/annals-n2-foot.png`): "THE DEBATES AND PROCEEDINGS IN THE
CONGRESS OF THE UNITED STATES ... THIRTEENTH CONGRESS—THIRD SESSION. COMPRISING THE PERIOD FROM SEPT. 19, 1814, TO MARCH 3, 1815,
INCLUSIVE. ... WASHINGTON: PRINTED AND PUBLISHED BY GALES AND SEATON. 1854." And the first words of the scan whose record says "The
congressional globe" are, in the machine's reading, that same title page ("... THIRTEENTH CONGRESS— THIRD SESSION ... GALES AND
8BAT0V. 18 64"). So five scans are one volume, printed in 1854, as you have it; the titles are 14. A title page also stands behind
the Works of 1853: it is in your saved words ("SEVENTH EDITION ... 1853").
- NOT SIGNED: "No title page stands behind any of these years, and one group rests partly on my memory"; "by my memory of the
  series"; the row "The Congressional Globe ...".
- WOULD SIGN: "Title pages stand behind two of these years: the Works of 1853, and the volume of the Annals, whose title page of
  1854 the checker read on one of its five scans. The rest are records and names. One of the five scans is recorded as 'The
  Congressional Globe'; its own title page shows it to be the Annals."

**5. "Do the two words change the sense?": I would not sign "a vague feeling in the room".**
Where: the page's first fold. The "indefinite and indistinct notion" of the paragraph before is the notion of what the bank will do
("that this bank is to reanimate public credit ..."), not the notion that something must be done; and he calls the impression
"strong". The nearer words are in the sentence just before the line, and they are already in your list of quotations.
- WOULD SIGN: "A little, by my reading. In the sentence before, Webster calls it 'an idea that nothing better can be obtained, and
  that it is necessary to do something': his 'impression' is that idea, strongly held and not weighed. A 'conviction' sounds like a
  belief that has been weighed."

**6. What was done, held against what it says.** All twenty points and the plain reader's are done as said, but for these.
- Point 12 names three things the check does not guard. Of the seven false things of my first report, one is mended ("origin" to
  "source"), two are named (the wrong source; fewer than four words), and four are neither mended nor named: curly marks in the write-up, straight marks in
  the shell, a search phrase as his words, the cut. And the print-out was not made again (finding 3).
- Point 6 calls "two later members of Congress" my count. I wrote "two later passages of the Congressional Record". The words the
  search shows do not say who speaks.
- Point 14 says that neither of us opened the scan recorded as the Globe, while the page and the reason ANNALS already said "five
  scans" of one volume. That is settled now (finding 4).
- The pictures of the page bear out what is said of the marks, the band of years and the two counts (I looked at two of them).

**7. Smaller sentences.**
- README section 2: "2 scans that name Webster and have none of the three". The church magazine of 1898 does not name him in any
  words the search shows. WOULD SIGN: "2 scans that have none of the three are left out as echoes: a law journal of 1890, which names
  Webster, and a church magazine of 1898 ('is the parent of disaster')."
- README section 1: "every scan through 1850 has the comma". WOULD SIGN with: "and the Annals of 1854 and the Abridgment of 1857,
  which print the old report, still have it."
- The page's fourth fold: "the rest are other sentences with the same few words". Seven places that the test did not keep are the line
  itself, misread ("must be lone", "must be 1 done", "by which done", "must lie- done") or broken by "quoth Daniel Webster"; their
  scans came in by another asking. WOULD SIGN: "the rest are other sentences with the same few words, or the line so misread at that place that the
  test missed it."
- The page's second fold: "Then books of Sumner's essays carried it". Eleven of the 22 scans are not books of essays (a treatise that
  another man finished, and a book about him). WOULD SIGN: "Then books by Sumner and about him carried it, all printed after his
  death in 1910."
- The page's second fold and README section 2: "two later members of Congress (4)". WOULD SIGN: "two later passages in the
  Congressional Record (4 scans)".
- "The column as it stands": the picture is eleven rows of it. WOULD SIGN: "the passage as it stands in the column".
- README section 6: "before it opened anything of mine". WOULD SIGN: "before it opened anything of mine but the search's kept
  answers". The page's last fold: "nothing with Webster's own words after 1903" wants "in these scans".
- The titles: "Congressional Record | 4 | 1873, 1874, 1876". The scans of 1873 and 1874 are one volume, one dated by the first day
  it covers. Nothing leans on it.

**8. Signed as they stand.** "He was not against acting: he had moved changes of his own." "The earliest print that I could find
... (I searched the scans of one large library; another may hold an earlier print.)" "(from memory, I would guess), and the wording
of his essay is the one that the later scans have." "That Sumner wrote from memory is my guess. What speaks for it: he had the right
words in print before, and gave the line three ways" (the sentence after it as in finding 2, and now Spear beside it). The fold on
the Library of Congress's search. Section 4 of the write-up, all four points.

Would I now sign the page's first screen as it stands: yes.

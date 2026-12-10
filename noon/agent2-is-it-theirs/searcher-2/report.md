*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

SEARCHER-2-QUOTES

Clock at start: Wed Dec  9 22:50:54 UTC 2026
Clock at end:   Wed Dec  9 23:28:13 UTC 2026

## The three Wikimedia hosts (asked for by the coordinator's message during the run)

- Requests made: en.wikiquote.org 2, en.wikisource.org 1, en.wikipedia.org 0. All three were requests for /robots.txt and nothing else. No request to api.php and none for any page was ever made. None was refused (each came back with the robots file).
- Why: read past line 120, the file says `User-agent: *` / `Disallow: /w/` with the only api exception `Allow: /w/api.php?action=mobileview&amp;`; that refuses `api.php?action=parse` to programs, so by the brief's own rule I left the hosts before the first file. Note for the brief: `head -120` stops exactly before that section (I read on with a second request to the robots file).
- Step 1 (Wikiquote) was therefore NOT DONE FOR ANY of the seventeen: Q02 Q06 Q10 Q14 Q18 Q22 Q26 Q30 Q34 Q38 Q42 Q46 Q50 Q54 Q58 Q62 Q66. Nothing from Wikisource was used either: every book text is from the Internet Archive.

## How the search was done instead

- Hosts fetched from: archive.org (robots read first: only /control/ and /report/ refused), quoteinvestigator.com (robots: nothing refused), tseliot.sites.luc.edu (its robots request answered 404, there is no such file; one page fetched). Robots read and host then LEFT: theweek.com (names AI crawlers with a ban). No other host was touched. Every request three seconds or more after the last to the same host, User-Agent research-script/1.0.
- Web searches (the search tool) as pointers only.
- Two kinds of evidence from archive.org: (a) the full text of a public-domain scan (`/stream/ID/ID_djvu.txt`), from which about a thousand characters each side were cut; (b) for books the Archive only lends, the SNIPPET its own full-text search returns from the book's scanned text. A snippet is the book's own words but is short, shows no page number, and I could not read around it. Where a row says "snippet" the evidence is of kind (b); I have still called it P where the book is the named person's own, and say so in each note. The coordinator may prefer to count those as weaker than P.
- The Archive's search hands back short runs, so each found file made from a search holds the snippets "as fetched" (the search marks the words asked for with {{{ }}}) and again with the marks taken out and white space joined; each found file made from a full text holds the passage as fetched and again with white space joined. Every source_words run was held by a program against its file (scripts/build_verdicts.py: 17 rows, 0 problems).
- Dates of Archive items are the Archive's catalogue dates and are sometimes wrong (a 1978 yearbook is catalogued 1957; a Bantam Thurber of the 1960s as 1933).
- Caution: the raw search answers under raw/ carry this machine's network address as the Archive echoed it back; the found/ files do not. Do not publish raw/.

## Count

attribution: OWN 14, BORROWED 1, NOT_THEIRS 0, UNTRACED 2. wording: EXACT 8, CLOSE 6, CHANGED 1, NA 2. evidence: P 13 (of which 5 rest on snippets only: Q06 Q30 Q34 Q42 Q58), S 2, N 2.

## The seventeen

**Q02 Bierce, Painting.** OWN, EXACT, P.
Searched the Archive's catalogue for The Devil's Dictionary and fetched the full text of the 1911 edition (a Cornell copy). The entry reads "Painting, n. The art of protecting flat sur- faces from the weather and exposing them to the critic." and goes on to a second paragraph and verses.
Doubt: small. The word "surfaces" is split at a line end in the scan's text, so the run I give has "sur- faces". Earlier newspaper printings were not looked for.

**Q06 Schuller, could not fail.** OWN, CLOSE, P (snippet).
Web search led to Quote Investigator's tracing (fetched, saved Q06-2): earliest form is Schuller's 1973 book, ch. 2, p. 11, "What goals would you be setting for yourself if you knew you could not fail?". The Archive's full-text search then found Schuller's own The Power of Being Debt Free (1985, with P. D. Dunn): "What would you attempt to do today if you knew you could not fail?" (Q06-1).
The wording exactly as it came, without "today", is in print by 1982 in another man's book and under Schuller's name in a 1987 quotation book (Q06-3); I did not find Schuller printing it without "today", hence CLOSE.
Doubt: only a snippet of the 1985 book was seen; the 1973 book is known to me only through Quote Investigator.

**Q10 Montgomery, trying and failing.** OWN, EXACT, P.
Full text of the 1908 Anne of Green Gables from the Archive; the sentence stands whole in ch. XXXV, The Winter at Queen's, at the foot of p. 397, spoken by Anne.
Doubt: none of weight.

**Q14 David Russell, which bridge.** UNTRACED, NA, N.
Web search (with and without the name) found no tracing. The Archive's full-text search, oldest first and again limited to before 1977, gives as earliest print Laurence J. Peter's Peter's Quotations (1977), which gives it to "David Russell" with no work (Q14-1); yearbooks of 1977-78 copy it, one under Peter's own name (Q14-2).
No work, speech or interview by any David Russell was found, nor which David Russell is meant. One variant sits in a Who's Who in the West entry whose date I could not fix.
Doubt: Peter may have had a source I did not find; Wikiquote was not consulted.

**Q18 Rudner, castles in the air.** BORROWED, CLOSE, S (weak).
The Archive's search finds the line in Newsmakers 1993, entry Rita Rudner: "... castles in the air, psychotics live in them?' My mother cleans them." People cited another daughterly jab" (Q18-1), the entry saying it draws on a People magazine profile (Q18-2). The first two clauses are an older joke: "A current joke has it that neurotics build castles in the air, psychotics live in them, and psychiatrists ..." in Science and in the American Journal of Psychiatry, August 1955 (Q18-3). Hence BORROWED: she adapts the joke and adds her own third clause.
Doubt, grave: the S is below the brief's standard. The reference book names People but I saw no date, only a snippet, and not the start of her sentence. No recording, transcript or book of hers was seen. A stricter reader would write UNTRACED with N.

**Q22 Santayana, condemned to repeat it.** OWN, EXACT, P.
Full text of The Life of Reason, vol. 1 (Reason in Common Sense, 1905; a 1906 printing) from the Archive; the sentence stands whole on p. 284 under the running head Flux and Constancy, after "when experience is not retained, as among savages, infancy is perpetual."
Doubt: small. "remember" is split at a line end in the scan ("remem ber"); the chapter number was not checked.

**Q26 Eliot, humor and something serious.** OWN, CHANGED, S.
Web search led to the International T. S. Eliot Society's quotations page (fetched, Q26-2), which lists "Humour is also a way of saying something serious." under "Note on James Thurber (1951)". The Archive's search shows what Eliot's sentence was, as quoted in 1954, 1959, 1961 and 1963: "It is a form of humor which is also a way of saying something serious. There is a criticism of life ..." (Q26-1), said of Thurber's work.
CHANGED because the words left out turn a remark about one man's kind of humor into a saying about humor at large.
Doubt: Eliot's statement was not seen in its first print (Time, 9 July 1951, by my recollection; a 1955 reprint of that Time article is on the Archive, Q26-3, but the sentence did not come up in it). All of this is second-hand; and CLOSE could be argued by someone who thinks the sense survives.

**Q30 the Whedons and Tancharoen, Even in the darkness.** OWN, EXACT, P (snippet).
The Archive's search finds the lines in the script printed in Dr. Horrible's Sing-Along Blog: The Book (2011): "PENNY (CONT'D) Even in the darkness / Every color can be found / And every day of rain / Brings water flowing / To things growing in the ground" (Q30-1, Q30-2); a 2012 companion calls it the laundromat scene.
Doubt: snippet only; I did not see the book's title page or credits, and did not check which of the four wrote the song. The four names are the film's writers.

**Q34 Schweitzer, own doctor inside.** OWN, CLOSE, P (snippet).
Web search pointed to Norman Cousins. The Archive's search finds the passage in Cousins's Anatomy of an Illness: "The witch doctor succeeds for the same reason all the rest of us succeed. Each patient carries his own doctor inside him. They come to us not knowing that truth. We are at our best when we give the doctor who resides within each patient a chance to go to work." (Q34-1).
"Every ... her or his ... inside" for "Each ... his ... inside him": the sense is the same, so CLOSE.
Doubt, grave: the only authority is Cousins's report of what Schweitzer said to him, printed about twenty years later; whether that counts as Schweitzer's "recorded" words is a judgment, and I found nothing of Schweitzer's own. The passage is already quoted in a magazine of November 1977, so an earlier print by Cousins exists that I did not see.

**Q38 Kennedy, the many who are poor.** OWN, EXACT, P.
The Archive's search, limited to 1961, gave The Department of State Bulletin of 6 February 1961, which prints the Inaugural Address of 20 January 1961; full text fetched. The sentence stands whole.
Doubt: none of weight.

**Q42 Quindlen, enough bookshelves.** OWN, CLOSE, P (snippet).
Web search pointed to "Enough Bookshelves", New York Times, 7 August 1991; two books of 1994 on the Archive cite it so, one with the page, A21 (Q42-1). The Archive's search then showed the essay's own text as reprinted in Thinking Out Loud (1993): "I would be most content if my chil- dren grew up to be the kind of" and "think decorating con- sists mostly of building enough bookshelves. That would give them an infinite number of worlds".
Quindlen wrote "decorating"; the quotation as it came has "interior decorating". One word put in, sense unchanged: CLOSE.
Doubt: two words of the sentence ("people who") were seen only in the quotation books; the newspaper was not fetched.

**Q46 Stowe, bitterest tears.** OWN, EXACT, P.
Full text of Little Foxes (1866) from the Archive has the sentence in the chapter Repression, but split over pp. 128-129 (Q46-2). The Archive's search limited to the 1860s found the first print, The Atlantic Monthly for April 1865, where it stands whole (Q46-1).
Doubt: small. The Atlantic paper is unsigned in the scan (Stowe wrote the series as Christopher Crowfield); I rest its being hers on the 1866 book.

**Q50 Webster, appearances and realities.** OWN, CLOSE, P.
Web search found nothing. The Archive's search for the second half, limited to before 1901, found the letter: Webster to Mr. Fuller, Salisbury, 6 October 1803, in The Private Correspondence (1857), vol. I, p. 146: "The world is governed more by appearance than reality, and therefore it is fully as necessary to seem to know something, as to know it in reality." (full text fetched, Q50-1). The form as it came is in Tryon Edwards's Dictionary of Thoughts by 1891 (Q50-3).
Doubt: Webster's first clause echoes Steele in The Tatler no. 168 (1710), "the Gross of Men are governed more by Appearances than Realities", a sentence also printed in Dilworth's school speller (Q50-2). I kept OWN because the second clause, the point, is his; "BORROWED in part" is arguable, and I treated Q18 the other way because there the borrowed part is word for word.

**Q54 Dame Edna, joke of the century.** UNTRACED, NA, N.
Web search (twice) and four Archive searches. Earliest prints found are quotation books: 2000, "If you can't laugh at yourself, you may be missing the colossal joke of the century. -Dame Edna" (Q54-1); the wording as it came from 2007 (Q54-2).
A web search summary says Edna put it to Jeffrey Archer on The Dame Edna Experience in the late 1980s ("if you can't laugh at yourself, you could be missing the joke of the century"). The site it cites names AI crawlers with a ban in its robots file, so I did not fetch it; a summary is a pointer, not evidence.
Doubt: this one is probably traceable to the show by someone who can see a record of it; if so the verdict would be OWN, CHANGED.

**Q58 Brian Adams, the art of patience.** OWN, EXACT, P (snippet).
The Archive's search for the whole passage as one phrase, limited to the 1980s, finds it entire and in order in How to Succeed by Brian Adams, catalogued 1985 (Q58-1); Life 101 (1990) reprints it.
Doubt: snippet only, no page; the scan misreads "to success" as "to-success"; I did not check who this Brian Adams is or whether 1985 is the first edition.

**Q62 Montaigne, don't discuss yourself.** OWN, CLOSE, P.
The Archive's search found the thought in Cotton's translation; full text of the Works (Hazlitt's revision of Cotton, ed. Wight, vol. 3) fetched: Book III, ch. 8, Of the Art of Conversation: "a man never speaks of himself without loss. A man's accusations of himself are always believed; his praises never." (Q62-1). The wording as it came is first found in Safir and Safire's Good Advice, 1982 (Q62-2).
A translation counts as CLOSE under the rule, and I found no named published translation with these words.
Doubt: the rendering turns Montaigne's statement into a command, which sits near CHANGED; the French was not fetched.

**Q66 George Moore, returns home to find it.** OWN, EXACT, P.
Full text of The Brook Kerith (1916) from the Archive; the sentence stands on p. 122, spoken by Jesus to Joseph, and runs on: "..., Jesus answered gently".
Doubt: none of weight; chapter number not checked.

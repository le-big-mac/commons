*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

SEARCHER-1-QUOTES

Clock at start: Wed Dec  9 22:50:26 UTC 2026
Clock at end:   Wed Dec  9 23:26:11 UTC 2026

## Requests to the three Wikimedia hosts

- **en.wikiquote.org:** 2 requests for the robots file and 20 to `api.php` (action=parse), 1.5 s apart, in one loop.
  - The first 18 were refused with 429 ("You are making too many requests to the API").
  - The last 2 were answered 200: the page of F. P. Adams, and a "missing title" for Life, the Universe and Everything.
  - The loop had no stop on a refusal, so 19 requests went out after the first 429. That was my fault.
  - I made no request to this host after the loop.
- **en.wikipedia.org:** 1 request for the robots file and 1 to `api.php` (the House season 1 episode table, for Q57), answered 200. None refused.
- **en.wikisource.org:** no request at all.
- **Robots file:** it says `Disallow: /w/` for all programs, which covers `api.php?action=parse`. I read it before the loop but went ahead on the brief's words for these hosts.
- **Step 1 not done:** Q01, Q05, Q09, Q13, Q17, Q21, Q25, Q29, Q33, Q37, Q41, Q45, Q49, Q53, Q57, Q61 (sixteen). It was done for Q65 only. What Wikiquote says of the others is known to me only through search summaries, and is marked as such below.
- **Kept and used:** the Wikiquote page of F. P. Adams (`Q65-1.txt`) and the Wikipedia episode table (`Q57-1.txt`).

## Count

- OWN 11: Q01 Q05 Q09 Q25 Q33 Q37 Q41 Q45 Q49 Q53 Q61
- BORROWED 1: Q29
- NOT_THEIRS 1: Q57
- UNTRACED 3: Q13 Q17 Q65
- NA 1: Q21, a proverb
- Wording: EXACT 4 (Q05 Q37 Q45 Q53), CLOSE 7 (Q01 Q09 Q25 Q29 Q33 Q41 Q61), CHANGED 1 (Q49)
- Evidence: P 11, S 2 (Q33 Q57), N 4 (Q13 Q17 Q21 Q65)

## Other things that went wrong or were not done

1. **A 403.** For books closed to programs I tried the Internet Archive's search-inside service once, on host ia801800.us.archive.org (its robots file is a 404). It answered 403 "Item not available". I left that host and did not try the sister servers.
2. **Fragments, not passages, for closed books.** For Q01, Q13, Q17, Q21, Q33, Q41, Q53, Q57, Q65 and the 1960 printing in Q05, the saved file holds only what archive.org's full-text search returns: one or two fragments of about a hundred characters, not a thousand on each side. I still wrote P for Q01, Q41 and Q53, because the fragment is the publication's own text in the library's transcription. If that is not enough for P, those three fall to S.
3. **No request log.** Every script pauses 3 s after each archive.org request, but I kept no log of request times.
4. **`report.md` not written.** The file-writing tool refused it; this text stands in my final message instead.

## Method

- **Search tool:** pointers only, thirteen queries of quotation words and names.
- **Internet Archive:** robots file read first (only /control/ and /report/ refused). I used metadata search, item metadata, the full text of open items through `/stream/ID/FILE_djvu.txt`, and the site's full-text search sorted by date for the earliest print. Catalogue dates of serials and Indian scans are often a series' first year; I say where I corrected for that.
- **Other hosts:**
  - www.thisdayinquotes.com: robots file allows all; one page, nothing in it for Q65.
  - web.archive.org: robots file is a 404; four requests for Q13, three of them redirects.
  - house-md-16cf4.web.app: only the robots request, answered "Site Not Found"; nothing fetched.
- **Saved files:** line 1 is the URL, line 2 the time, then the passage as fetched. Below that the same passage stands again with HTML entities resolved and white space joined, because OCR text breaks lines inside sentences. Every `source_words` was cut out of the saved file by program (`scripts/build_verdicts.py`), not typed.
- **OCR:** the texts are machine transcriptions; I looked at no page images.

## The seventeen

**Q01 Billy Joel, "It's okay if you mess up. You should give yourself a break." OWN, CLOSE, P.**
- Searched: the search tool twice; archive.org full text in five phrasings.
- Found: Newsweek vol. 106 (July–December 1985), on "Billy Joel, 36" and his song about teenage suicide: "message is, 'It's OK to screw up; you should give yourself a break'."
- The "mess up" form first appears in Amy E. Dean, Night Light (Hazelden, 1986), also after "The message is,". It is either the same remark softened or another paper's report; a search summary names an AP interview by Mary Campbell, Sept 1985, which I did not see.
- Doubt: fragments of a closed volume only; issue and page not made out; year inferred from the volume number and his age. CLOSE assumes "screw up" to "mess up" does not shift the sense.

**Q05 Maxwell Maltz, "We find no real satisfaction or happiness in life without obstacles..." OWN, EXACT, P.**
- Found: the full passage in The New Psycho-Cybernetics (2001, edited after his death by Dan S. Kennedy), ch. 8, p. 136: "We are built to conquer environment, solve problems, achieve goals, and we find no real satisfaction...".
- The 1960 Prentice-Hall book is closed; its search fragment has the same words as far as it runs (to "conquer and").
- The quotation is the tail of a longer sentence.
- Doubt: the saved passage is from a revised edition and a reader's upload; the 1960 text rests on a fragment.

**Q09 Bertrand Russell, "...so absolutely absurd that only very learned men..." OWN, CLOSE, P.**
- Found: My Philosophical Development (1959), ch. 13 "Language", pp. 147–148 of an Indian reprint: "This is one of those views which are so absurd that only very learned men could possibly adopt them."
- The book has no "absolutely", and no copy with it turned up in archive.org's full texts.
- The view meant is that words can be compared only with other words, never with facts.
- Doubt: whether one added intensifier is CLOSE (my choice) or CHANGED; page numbers are the reprint's.

**Q13 Gordon Atkinson, "I write because I'm afraid to say some things out loud." UNTRACED, N.**
- Found: one print only, Questions Writers Ask (2010), credited "- Real Live Preacher, Real Live Preacher, weblog". That is his pen name and weblog, with no date.
- The weblog's archived front page of 9 Dec 2004 does not hold the words; I tried no other archived page.
- A search summary reports a 2004 Christianity Today interview with the same thought in other words (not fetched).
- Verdict: untraced by the rule, since the credit names no post or date. Probably his.

**Q17 Eleanor Roosevelt, "I think that somehow, we learn who we really are..." UNTRACED, N.**
- Found: earliest real print 1977, in Laurence J. Peter, Peter's Quotations (no source given), and a King Features column of 28 March 1977 in four newspapers.
- Nothing in her lifetime in date-sorted full-text searches; a hit catalogued 1922 is a 1980s yearbook.
- Peter has "I think somehow, we learn", without "that".
- A search summary says Wikiquote cites Peter's book as 1972, p. 5; the archive.org copies are dated 1977.
- No other author found, so not NOT_THEIRS. Doubt: her My Day columns were not searched by themselves.

**Q21 Japanese Proverb, "When the character of a man is not clear to you, look at his friends." Proverb, NA, N.**
- Found: earliest print in these words is S. G. Champion, Racial Proverbs (1938); then quotation books from 1989.
- The fragment does not show which people Champion files it under; fragments of prints of 1991 and 1996 call it Japanese.
- No Japanese text seen. Age: 1938 in English; older in East Asia by repute only (unchecked).

**Q25 Havelock Ellis, "It is only the great men who are truly obscene. If they had not dared..." OWN, CLOSE, P.**
- Found: Impressions and Comments, Third Series 1920–1923 (Constable, 1924), entry of November 27 [1922], pp. 199–200.
- Both sentences are there, exact, but two sentences stand between them that the quotation drops without a mark.
- Not in the first series nor in More Essays of Love and Virtue (both fetched and searched).
- Doubt: CLOSE or CHANGED for a silent cut; the year is inferred from the nearest dated heading.

**Q29 Samuel Butler, "It is better to have loved and lost than never to have lost at all." BORROWED, CLOSE, P.**
- Found: The Way of All Flesh, ch. LXXVII (Penguin 1947 reprint, p. 311): "is it not Tennyson who has said: ''Tis better to have loved and lost, than never to have lost at all'?"
- It is a deliberate twist of In Memoriam XXVII (seen as a fragment, `Q29-2.txt`).
- A 1925 edition prints "loved at all", the joke mended away; a 1908 Fifield text keeps "lost".
- Doubt: BORROWED by the rubric's word "adapting"; the point of the line is Butler's, and OWN is defensible. This is my least sure category call.

**Q33 Orson Welles, "I hate television. I hate it as much as I hate peanuts..." OWN, CLOSE, S.**
- Found: J. B. Simpson, Best Quotes of '54, '55, '56 (1957): "Orson Welles, quoted by Marie Torre, New York Herald Tribune, October".
- His Contemporary Quotations (1964) gives "New York Herald Tribune, Oct. 12".
- Newsweek of October 1956 has "Actually I hate television. I hate it as much as peanuts. But I can't stop eating".
- All have "as much as peanuts", not "as much as I hate peanuts".
- Doubt: the column itself not seen; the year 1956 is inferred; all are fragments of closed items.

**Q37 André Gide, "Obtain from yourself all that makes complaining useless..." OWN, EXACT, P.**
- Found: Later Fruits of the Earth (Les nouvelles nourritures, 1935), Book IV, near the end, in Dorothy Bussy's translation (Secker &amp; Warburg 1949, reprint 1952), pp. 255–256, word for word.
- Doubt: the French was not seen.

**Q41 Jane Wagner, "I always wanted to be somebody, but I should have been more specific." OWN, CLOSE, P.**
- Found: The Search for Signs of Intelligent Life in the Universe (1985 programme and 1986 book, both closed): "All my life I've always wanted to be somebody. But I see now I should have been more specific."
- The short form is in print from 1990, mostly under Lily Tomlin's name; she performed it and Wagner wrote it.
- Nothing reliably earlier than 1985 under any name.
- Doubt: fragments only; I did not see who speaks or the page; P may be too generous.

**Q45 Longfellow, "The love of learning, the sequestered nooks, And all the sweet serenity of books." OWN, EXACT, P.**
- Found: Morituri Salutamus, in The Masque of Pandora and Other Poems (Boston: Osgood, 1875), p. 88.
- No doubt.

**Q49 William Cobbett, "To be poor and dependent is very nearly an impossibility." OWN, CHANGED, P.**
- Found: Advice to Young Men, Letter II (To a Young Man), paragraph 54: "To be poor and independent is very nearly an impossibility."
- The quotation as it came has lost the "in", and with it the sense.
- Doubt: none about the text; one edition seen.

**Q53 Douglas Adams, "It is a mistake to think you can solve any major problems just with potatoes." OWN, EXACT, P.**
- Found: Life, the Universe and Everything (1982), in printings from 1982 to 1991 by full-text search.
- The saved fragment begins "is a mistake to think you can solve..." and goes on "For instance, there was once".
- Doubt: a fragment of a closed book; chapter not seen; P may be too generous.

**Q57 David Shore, "Like I always say, there's no 'I' in 'team'..." NOT_THEIRS, S.**
- Found: the line is House's in "DNR" (season 1, episode 9, 1 Feb 2005), whose credited writer is David Foster (Wikipedia's episode table).
- Books print the line from 2006; one of 2012 prints it as "—David Shore, House M.D., DNR, 2004", which is how the creator's name comes to stand under it.
- The "no I in team, but there is a me" joke was already in print in 1998 and 1999 (`Q57-5.txt`, `Q57-4.txt`).
- Doubt, grave: the tie between line and episode rests on that book and a search summary, with no transcript fetched. A showrunner may also write lines in an episode credited to another, so "not his" means "not credited to him".

**Q61 Victor Hugo, "Winter is on my head, but eternal spring is in my heart." OWN, CLOSE, P.**
- Found: Arsène Houssaye, Les Confessions, livre XLI "Chez Victor Hugo", under "Janvier 1874", pp. 294–295. At a dinner of four believers and four atheists Hugo says: "L'hiver est sur ma tête, le printemps éternel est dans mon âme".
- In English by 6 Jan 1877 (Friends' Intelligencer: "Winter is on my head, and eternal spring is in my heart").
- Barbou's life of Hugo (1881) prints it and names Houssaye as the reporter.
- So it was said and printed in Hugo's lifetime, but never in a work of his own.
- Doubt: OWN stretches "speech" to table talk written down by a literary guest; "heart" for "âme" and the "but" are the translator's; the first print of Houssaye's report was not found.

**Q65 Franklin P. Adams, "To err is human; to forgive, infrequent." UNTRACED, N.**
- Found: not on his Wikiquote page (fetched before the stop).
- In archive.org's full texts it appears only from 1994, first under the name Franklin P. Jones, and under Adams from 2004. Adams died in 1960.
- One page of thisdayinquotes.com on "To err is human" variants does not have it.
- It is a twist on Pope (from memory, not fetched); if traced to Adams it would be BORROWED.
- Doubt: his columns are in no text I could search; Jones is as likely.

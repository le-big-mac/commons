*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

SEARCHER-4-QUOTES

Clock at start: Wed Dec  9 22:50:36 UTC 2026
Clock at end:   Wed Dec  9 23:23:24 UTC 2026

Tally. Attribution: OWN 14, NOT_THEIRS 1, UNTRACED 2, BORROWED 0. Wording: EXACT 10, CLOSE 3, CHANGED 1, NA 3. Evidence: P 12, S 3, N 2. Kind: person 16, scripture 1.

## What I did against the letter of the rules, and what I left (read this first)

- WIKIQUOTE. The robots file of en.wikiquote.org says, for all programs, `Disallow: /w/` (only `api.php?action=mobileview` is allowed), with the comment "Friendly, low-speed bots are welcome viewing article pages, but not dynamically-generated pages please." On its letter that covers `/w/api.php?action=parse`. The brief has two rules that pull apart here: leave a host whose robots file refuses the path, and use these three hosts "through api.php only". I followed the particular rule (api.php, one request at a time, 1.1 s apart) and I tell it here so that you can judge. Ten requests were answered (seven pages: Singer, Henri, Russell, Feynman, Gladwell, Huxley, Sills; three "missing title": Hugh MacLeod, Sara B. Cooper, Gallagher (comedian)). The eleventh was answered 429, "You are making too many requests to the API". MY FAULT: the loop did not stop there, and six more requests went out and were refused before I saw it. I then left the host for good. So step 1 was NOT done for Kate Reid, John Clarke, Oprah Winfrey, Daniel Webster, Ecclesiasticus and Al Capone.
- WIKISOURCE AND WIKIPEDIA. I read the robots file of en.wikisource.org (the same file), and, with that 429 fresh from the same service, made no request at all to en.wikisource.org or en.wikipedia.org. The same texts came from the Internet Archive and ebible.org.
- Hosts read and then left: house.fandom.com (403 with a challenge, on the robots file itself). Hosts never tried: nytimes (the 1978 magazine), newyorker, imdb, all quotation sites.
- web.archive.org answers 404 for its robots file (there is none); I took that as no refusal and kept the archive.org pace.
- The search tool was used for pointers only (about a dozen searches); nothing in the table rests on its summaries except where a note says "search pointer".
- One batch of seven searches ran past two minutes (the Internet Archive grew slow) and was moved to the background by the shell; it stayed one request at a time. No two requests to one host were closer than three seconds (Wikiquote: 1.1 s).
- The files under raw/ that are replies of the Internet Archive's search service carry, in the service's own echo, the address of this machine. Nothing under found/ does (checked by program). Do not publish raw/.
- This report was not written to disk by me: the Write tool refused a report file from a subagent, and I did not go round it. The text was returned in my final message.

## How the saved files are made

- found/QNN-k.txt: line 1 the URL, line 2 the fetch time, then the passage as fetched. Because OCR texts break lines inside a quotation, each file then has a marked second copy of the same passage in which only runs of white space are made one space; source_words stand in that copy letter for letter (bin/mk_tsv.py held all seventeen against their files before writing the table).
- Many passages are SNIPPETS from the Internet Archive's full-text search (archive.org/services/search/beta/page_production/?service_backend=fts): a few words either side of the phrase, from the OCR of a scan. For these the file holds the piece of the reply as fetched and a marked decoded copy (JSON escapes decoded, white space made one, the highlight marks {{{ }}} taken out). A snippet is not a thousand characters each side; where I rest on one, the note says so. Adding `AND identifier:ITEM` to the query searches inside one book, which is how the contexts were got.
- OCR flaws are left as they stand in source_words.

## The seventeen

Q04 Singer. OWN / EXACT / S. Not on Wikiquote's Singer page. The web search found nothing. Full-text search: Bartlett's Familiar Quotations, 15th ed. (1980), prints the exact words as Singer quotation 13 with "Ib.", and its Singer entries name "Richard Burgin in the New York Times Magazine [November 26, 1978]" (Q04-3, Q04-4, Q04-5). Primary seen for a close form only: Conversations with Isaac Bashevis Singer (Singer and Burgin, 1985): "know what a person thinks, not by what he tells us, but by his actions." (Q04-1). I rest the row on Bartlett because it has the feed's words; if you would rather rest on what I saw of his own book, it is OWN / CLOSE / P.
Doubt: the chain of "Ib." back to the magazine is pieced from four snippets; I did not see the column, nor the magazine.

Q08 Henri. OWN / EXACT / P. Not on Wikiquote's Henri page. The Art Spirit (Lippincott, copyright 1923, the 1930 printing), p. 6, a paragraph of its own: "Cherish your own emotions and never undervalue them." (Q08-1, library scan OCR.) No doubt of substance.

Q12 Russell. OWN / EXACT / P. Wikiquote: under Unpopular Essays (1950), sourced (Q12-3). The scan of Unpopular Essays has the sentence under the running head of "An Outline of Intellectual Rubbish" (Q12-1), but its OCR is garbled there, so source_words are taken from clean snippets of Russell's own later collections that reprint the essay (Q12-2).
Doubt: none on the words; the 1943 first printing not seen, and the catalogue date of the scanned copy (1921) is plainly wrong.

Q16 Feynman. OWN / EXACT / P. Wikiquote: under "The Value of Science" (1955). Caltech's transcription of the address (live page 404; the Wayback Machine's 2017 copy saved, Q16-1). The quotation is the first half of a sentence; the rest is "and when he talks about a non-scientific matter, he will sound as naive as anyone untrained in the matter." Spelling non-scientific in the source.
Doubt: small; the issue of Engineering and Science is from my memory.

Q20 MacLeod. OWN / EXACT / P. No Wikiquote page. His own page "how to be creative (long version)", posted 22 Aug 2004, as archived 30 Dec 2005: the summary under point 17 (Q20-1). The live site has been rebuilt and no longer has it. No doubt of substance.

Q24 Gladwell. OWN / EXACT / P (weak). Not on Wikiquote's page. The words stand in Blink (2005) as far as I can see it: two user-uploaded copies of the e-book on the Internet Archive give the two sentences in a search snippet, and a 2014 management book quotes them as his (Q24-1).
Doubt: no library scan, no chapter or page seen; this P is the thinnest of the twelve. If you count only vouched copies, call it N for evidence and keep OWN as likely.

Q28 Sara B. Cooper. OWN / EXACT / S. No Wikiquote page under her name; web search found nothing. Full-text search: Small Screen, Big Picture: Television and Lived Religion gives the line as a nun's to House in the first-season episode "Damned If You Do" (Q28-1, -2, -4); Richardson, Television Dramatic Dialogue (2010) has "season 1, episode 5, 'Damned If You Do,' written by Sara B. Cooper" (Q28-3).
Doubt: the episode itself not seen; a character's line in a staff-written series is hers only as the credited writer; a transcript set on huggingface had no first season.

Q32 Huxley. OWN / CLOSE / P. Not on Wikiquote's page. "On the Educational Value of the Natural History Sciences" (St. Martin's Hall, 22 July 1854), Lay Sermons (1880 printing), p. 77 (Q32-1). Source: "Science is, I believe, nothing but ... only so far as"; the feed drops "I believe" and has "only as far as".
Doubt: none of substance; the OCR has two flaws inside the run.

Q36 Gallagher. UNTRACED / NA / N. Wikiquote: no page "Gallagher (comedian)" (a search pointer shows one titled "Gallagher", which I could no longer read). Two web searches and three full-text searches: no show, record or interview. Earliest prints: an unsigned kindred joke in a 1987 joke book, a 1992 newsletter, the feed's form in 1996 (Q36-1, Q36-2).
Doubt: it is very likely his stage material; I simply have no record of it.

Q40 Sills. OWN / EXACT / S. Wikiquote: cited to The Beacon Book of Quotations by Women (1992). That book cites "Beverly Sills, in Ms. (1979)"; The Decade of Women: A Ms. History of the Seventies (1980) prints the words over her name and office (Q40-1, Q40-2).
Doubt: the 1979 issue not seen, and "Ms. (1979)" is a year, not an issue or page: S at its loosest.

Q44 Kate Reid. UNTRACED / NA / N. Wikiquote not read (429). Web search: quotation lists only. Full-text search: Peter's Quotations (1977) is the earliest, with her name and nothing more; then Fitzhenry (1983) and many (Q44-1, Q44-2).
Doubt: a Canadian newspaper or magazine interview before 1977 is the likely source and I did not find it.

Q48 "John Clarke". OWN / CLOSE / P. Wikiquote not read (429). J. Maurice Clark, Studies in the Economics of Overhead Costs (1923), p. 120: "In a sense, knowledge is the only instrument of production that is not subject to diminishing returns." (Q48-1.)
Doubts, two: I take "John Clarke" for John Maurice Clark (quotation sites, as pointers, say "J. M. Clarke" and even his father J. B. Clark); and the feed cuts the hedge "In a sense," which a stricter reader would call CHANGED.

Q52 MacLeod. OWN / EXACT / P. The same page as Q20, under point 2; the quotation runs across a paragraph break (Q52-1). No doubt of substance.

Q56 Winfrey. OWN / CLOSE / P. Wikiquote not read (429). Web search found nothing. Full-text search: her own Food, Health, and Happiness (2017) prints "WHEN YOU INVITE PEOPLE TO YOUR HOME YOU INVITE THEM TO YOURSELF." as a display line (Q56-1); the saying was in print as hers in 2007 and 2008 with "I really believe that" and "I think that".
Doubt: the first utterance (before 2007, probably spoken) not found; the book page seen only as a snippet.

Q60 Webster. OWN / CHANGED / P. Wikiquote not read (429). Speech on the Bank of the United States, House of Representatives, 2 Jan 1815, in Speeches and Forensic Arguments (1830), p. 225: "A strong impression that something must be done, is the origin of many bad measures." (Q60-1.) The feed's "conviction ... parent" is in print as his from 1887 (Q60-2).
Doubt: the sense is the same, and you may hold this CLOSE; I followed the rule that a word of substance changed is CHANGED (two are). I cannot rule out that Webster himself reworded it somewhere I did not search.

Q64 Bible. scripture / OWN / EXACT / P. Ecclesiasticus (Sirach) 9:10, word for word the King James Version (Q64-1, from ebible.org).
Doubt: only of naming: the book is in the Apocrypha, so "Bible" is true of Catholic, Orthodox and 1611 King James Bibles and not of most Protestant ones.

Q68 Capone. NOT_THEIRS / NA / P (for the earlier prints). Wikiquote not read (429). The catchword is in The New York Times of 20 Aug 1858 and in the Congressional Globe for 1858, some forty years before Capone was born (Q68-1, Q68-2). Kobler's biography says only "He was credited with the slogan" (Q68-3).
Doubt: he may well have repeated it (that would be BORROWED); I found no dated utterance.

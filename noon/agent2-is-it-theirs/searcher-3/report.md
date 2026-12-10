*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

SEARCHER-3-QUOTES

Clock at start (date -u): Wed Dec  9 22:50:31 UTC 2026
Clock at end   (date -u): Wed Dec  9 23:25:54 UTC 2026

## Requests to the three Wikimedia hosts

- **en.wikiquote.org: 19 requests.** Two were for robots.txt (the first reading was cut at 120 lines, so I read the rest in a second command). Seventeen were api.php?action=parse, one per quotation, 1.3 s apart, between 22:51:47 and 22:52:11 UTC.
- **Refused: ten**, all with 429 ("too many requests to the API"): the first ten of the run (Q03 Q07 Q11 Q15 Q19 Q23 Q27 Q31 Q35 Q39).
- **My fault in that run:** the loop did not stop at the first 429. Nine more requests went to a host that had already refused, and the seven after those were answered 200.
- **Answered:** Q43 Q55 Q63 Q67 (page fetched, quotation not on it) and Q47 Q51 Q59 (no such page: missingtitle). I kept and used those seven replies.
- **en.wikisource.org: 0 requests. en.wikipedia.org: 0 requests.**
- **Step 1 not done for:** Q03 Q07 Q11 Q15 Q19 Q23 Q27 Q31 Q35 Q39.
- The robots file does say `Disallow: /w/` for all agents. I read it first, saw that it did not agree with the brief's "through api.php only", and followed the brief. I made no request to these hosts after 22:52:11.

## Tally

- OWN 11 (EXACT 5: Q07 Q11 Q43 Q51 Q55; CLOSE 2: Q59 Q67; CHANGED 4: Q19 Q31 Q35 Q63)
- BORROWED 2 (Q15 CHANGED, Q23 EXACT)
- NOT_THEIRS 0
- UNTRACED 3 (Q03 Q27 Q39)
- NA 1 (Q47, kind unknown)
- Evidence: P 13, S 0, N 4. Of the thirteen P, six are by snippet only (Q15 Q31 Q51 Q59 Q63 Q67).

## Other things short of the brief

1. **Snippet-only evidence.** Six sources are books the Internet Archive lends but does not open to programs; their full-text pages came back as an empty shell. One try at the search-inside service on ia800101.us.archive.org (no robots file, 404) was answered 403, and I left it. For these I rest on what the Archive's own full-text search returns: short runs of its transcription of the scan. That is the source's own text, so I marked P. It is not "a thousand characters on each side", I could not read the sentences around, and chapter and page are unseen. Each such saved file says at its head what it is.
2. **Hosts read and left** because their robots files ban AI crawlers by name: www.pbs.org (Q19) and projekt-gutenberg.org (Q23, the German).
3. **The saved files.** For full texts: the passage as fetched (tags stripped), then the same passage again with line breaks turned to single spaces, because the scans break lines mid-sentence. For snippets: each run as returned, and again with the search marks {{{ }}} taken out.
4. **Search tool.** Web searches were made with the search tool, whose User-Agent I cannot set. Every file was fetched by curl as research-script/1.0. archive.org and other hosts were paced at three seconds or more.
5. **report.md.** The file tool refused it; this text is the report.

## The seventeen

### Q03 Navratilova, "The moment of victory is much too short..." : UNTRACED, N
- Wikiquote: not done (429). Web search with the name: quotation sites only, none naming an interview or book.
- Archive full text, two phrasings, all 113 hits checked by date and author: quotation collections only, earliest dated 1995. One item "dated 1963" is a sixty-year compilation. Nothing by Navratilova herself.
- No source either way. Doubt: a newspaper interview of the 1980s would not be in what I searched.

### Q07 Chesterton, "A good novel tells us the truth about its hero..." : OWN, EXACT, P
- Wikiquote: not done (429).
- Archive, full text read: Heretics (New York: John Lane Company, 1905), ch. XV "On Smart Novelists and the Smart Set", first paragraph. The sentence is whole and exact; it goes on "It does much more than that, it tells us the truth about its readers".
- Doubt: only the page number (195 or 196: the scan's numbers and the contents list disagree). An American printing, not the London one.

### Q11 Locke, "I have always thought the actions of men the best interpreters of their thoughts." : OWN, EXACT, P
- Wikiquote: not done (429).
- Archive, full text read: Essay Concerning Human Understanding, Book I, ch. 3 (No innate practical principles), section 3, in a London edition of 1825, p. 22. A whole sentence ("I answer, first, I have always thought ...").
- Doubt: none on the words. I saw an 1825 printing, not the 1690 text, and chapter numbering differs between editions.

### Q15 Toffler, "The illiterate of the 21st century..." : BORROWED, CHANGED, P (snippet)
- Wikiquote: not done (429). Web search: several sites call it a conflation of two sentences of Future Shock (pointer only).
- Archive snippets of the 1970 Random House scan: "Tomorrow's illiterate will not be the man who can't read; he will be the man who has ...", directly after "Psychologist Herbert Gerjuoy of the Human Resources Research Organization".
- One sentence earlier is Toffler's own "By instructing students how to learn, unlearn and relearn, a powerful new dimension can be added to education."
- So the quotation as given is in neither sentence. The frame is Gerjuoy's as quoted by Toffler, the triplet is Toffler's, and "21st century" and "and write" are in neither.
- Doubt: NOT_THEIRS is arguable. The end of Gerjuoy's sentence ("not learned how to learn") I have only from the search pointer. Chapter 18 is from the pointer too. Whether Toffler later said the joined form: not looked for.

### Q19 Gardner, "We are continually faced with a series of great opportunities..." : OWN, CHANGED, P
- Wikiquote: not done (429). Web search: one site says it finds no primary source. PBS's page (not fetched, robots) gives another form for 1965: "What we have before us are some breathtaking opportunities disguised as insoluble problems".
- Archive, full text read: an NASSP interview (Bulletin, 1988–89; booklet 1991) in which Gardner himself says "great opportunities are often brilliantly disguised as insoluble problems". That is the row's source: his words, without the opening frame, hence CHANGED.
- Archive snippets show the fuller sentence given to him from 1966 on: "Quoted in Reader's Digest, Mar 1966"; Time 1967; "We are all faced with ..." 1967; "We are all continually faced with ..." signed with his name, 1969; exactly as given, 1973.
- His posthumous book (2003) reports the "breathtaking opportunities" form as said in his tenure at HEW.
- Doubt: a speech or text of his from 1965–66 with nearly these words very likely exists and I did not see it; against it the wording would be CLOSE. One hit the Archive dates 1962 (a seminary serial) I could not date; if truly 1962 it would matter.

### Q23 Heine, "The Romans would never have found time to conquer the world..." : BORROWED, EXACT, P
- Wikiquote: not done (429).
- Archive, full text read: Leland's translation (Works of Heinrich Heine, vol. II, 1891, Pictures of Travel, "Ideas", ch. VII, p. 308) has the sentence word for word (the scan reads "Eomans"). So EXACT under the translation rule.
- Leland's footnote at the sentence: "Heine took this idea almost verbatim from the Epistolae Obscurorum Virorum."
- One further search (snippets): a 1956 quotation book says "Source in Epistolae Obscurorum Virorum". A 1960 study quotes the Epistolae's mock argument that one "occupied in labour unceasing cannot learn Latin; but Caesar was ever at War".
- BORROWED because he was adapting an older conceit; the sentence itself is his.
- Doubt: a judge who wants the same words says OWN. I did not see the Epistolae's letter or the German.

### Q27 John Green, "How do you paint night when it is essentially invisible?..." : UNTRACED, N
- Wikiquote: not done (429). Four web searches (with the name, without it, the second sentence alone, and with his works named): no page carries these words.
- Archive full text, both sentences: 0 hits each. Nothing found under any name; I do not know which John Green is meant.
- Doubt: a video or podcast transcript would escape both searches.

### Q31 Klee, "A single day is enough to make us a little larger." : OWN, CHANGED, P (snippet)
- Wikiquote: not done (429).
- Archive snippets of The Diaries of Paul Klee, 1898–1918 (University of California Press, 1964): "Yet the pose didn't last long; a single day is enough to make us a little larger or, another time, a little smaller".
- The quoted words are verbatim but begin mid-sentence and stop before "or, another time, a little smaller". The cut turns "a day can make us larger or smaller" into "a day makes us larger": words left out so that the point shifts, CHANGED.
- Doubt: a judge who sets the cut aside says EXACT. Entry number, date, page, translators and the German: not seen.

### Q35 Lincoln, "The probability that we may fail in the struggle..." : OWN, CHANGED, P
- Wikiquote: not done (429).
- Archive, full text read: the pamphlet "Speech of Mr. Lincoln, at a political discussion, in the hall of the House of Representatives, December 1839, at Springfield, Illinois", last paragraph: "that we may fall in the struggle ought not to deter us from the support of a cause we believe to be just ; it shall not deter me."
- One word differs, fall/fail. I ruled CHANGED by the letter ("a word of substance is another"). "Fail" is in print by 1865. The quotation also drops "; it shall not deter me".
- Doubt: the sense hardly moves, and CLOSE is the other honest reading. The day of the speech I did not see.

### Q39 Galbraith, "Economics is extremely useful as a form of employment for economists." : UNTRACED, N
- Wikiquote: not done (429). Two web searches: sites and later books saying "Galbraith once said", no work named.
- Archive full text, five searches, 117 hits checked: no book of his.
- The New York Times Index 1974 has "Prof J K Galbraith saying noted: 'Economics is extremely [word lost] as a form of employment for economists', Ja 6,III": noted as his in the paper of 6 January 1974. Also in print December 1974, 1979 (under his name) and 1982.
- By the letter no work, speech or interview of his is found, so UNTRACED.
- Doubt: this is the row a second judge is most likely to change. With the 1974 newspaper note taken as a record it is OWN, EXACT, S. I did not see the article.

### Q43 Margaret Cho, "Just because you are blind, and unable to see my beauty..." : OWN, EXACT, P
- Wikiquote (API): not on her page.
- Web search pointed to her own site; its search led to her weblog post "Beautiful", 23 March 2006. The sentence stands there whole and exact, answering a DJ's "What if you woke up tomorrow, and you were beautiful?".
- Her own page "Quotations" (2009) lists the line with that date.
- Doubt: none. The page also carries a 2010 date, presumably an edit.

### Q47 Unknown, "Any sufficiently advanced bureaucracy is indistinguishable from molasses." : unknown, NA, N
- Wikiquote: no page "Clarke's three laws". Two web searches: no dated origin.
- Archive full text: 5 hits, the earliest two books of 2010 (signed "ANONYMOUS WIT" and "Unknown"), then 2014.
- A play on Clarke's third law (from memory, unchecked). Age: in print by 2010; an earlier life on line is likely and not shown.

### Q51 Mary Kay Ash, "People fail forward to success." : OWN, EXACT, P (snippet)
- Wikiquote: no page for her. Web search: sites only.
- Archive snippets: Mary Kay on People Management (Warner, 1984): "we have a popular saying that is most applicable to company managers: 'People fail forward to success.'", under a heading of the same words.
- Also Mary Kay (1981): "one of my favorite expressions is, 'We fail forward to success.'"
- No dated print of the phrase before 1981 among 93 hits, so OWN.
- Doubt: she gives it as a house saying, not as newly made, and one search of one library does not show nobody said it before. Chapter and page unseen.

### Q55 Mary Howitt, "For visions come not to polluted eyes." : OWN, EXACT, P
- Wikiquote (API): not on her page. Web search: nothing.
- Archive full text, 44 hits (the 40 best listed). Read in full: Fisher's Drawing Room Scrap-Book, MDCCCXLI, "with poetical illustrations by Mary Howitt", poem "English Churches", pp. 22–23, the line closing the second stanza.
- A whole line of verse, exact. Reprinted in papers of February–March 1841.
- Doubt: none of substance. I did not look for the poem in her later collections.

### Q59 Kay Ryan, "Who would have guessed it possible that waiting is sustainable. A place with its own harvest." : OWN, CLOSE, P (snippet)
- Wikiquote: no page for her.
- Archive snippets: Say Uncle (Grove Press, 2000) and The Best of It (2009): "Who would have guessed it possible that waiting is sustainable— a place with its own harvests." The title "Patience" comes from two books that cite it.
- A dash, not a full stop, and "harvests": small differences, CLOSE.
- Doubt: verse lines are lost in the snippet. A New Yorker printing (date unseen) may come before the book. Page unseen.

### Q63 Peter De Vries, "My father hated radio and could not wait for television to be invented..." : OWN, CHANGED, P (snippet)
- Wikiquote (API): not on his page. Web search: sites only.
- Archive: the "invented" form appears only in quotation books. A search for "couldn't" found the novel, Comfort Me with Apples (Little, Brown, 1956): "... most people's handwriting. He hated radio and couldn't wait for television to be perfected so he could hate that too."
- "Invented" for "perfected" is a word of substance changed, and "My father" stands for "He": CHANGED, though the joke is the same.
- Doubt: I did not see who "He" is (the snippet stops), nor chapter and page. Whether De Vries elsewhere used "invented" is open.

### Q67 Etty Hillesum, "I do believe it is possible to create..." : OWN, CLOSE, P (snippet)
- Wikiquote (API): not on her page.
- Archive snippets of An Interrupted Life (Henry Holt printing, 1996): "... do believe that it is possible to create, even without ever writing a word or painting a picture, by simply molding one's inner life. And that too is a deed.", just before the heading "2 April". The British printings of 1983 and 1985 read "moulding".
- The quotation drops "that"; otherwise word for word the published translation. CLOSE.
- Doubt: the word before "do believe", the translator's name, the year of the entry and the Dutch were not seen.

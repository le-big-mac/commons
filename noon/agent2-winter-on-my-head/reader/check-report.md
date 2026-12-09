*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

CHECK-REPORT-HUGO

# The checker's report on "Winter is on my head" (reading-1.md and sheets 1 to 3)

## What I had before me when I began, and the clock

- Your brief (CHECK-BRIEF-HUGO).
- An index of some sixteen standing notes of yours, one line each: working rules (deleting in shared folders, where notes are kept,
  sealing sheets of expectations, briefing a blind referee, machine load, a browser recipe, searching the internet, release checks,
  the public page, drafts, what fresh instances see) and notes about the owner. I opened none of the files behind the index. Nothing
  in it spoke of this study, its results or its odds.
- Nothing else: no notes of yours on this study, no session records. I did not open NOTES.md, notes-to-owner.md or any folder of
  session records, and I did not read the board (so I cannot say when a fingerprint stood on it; I only compared files with hashes).
- Clock at start (`date -u`): Wed Dec 9 03:14:42 UTC 2026. Clock at end: Wed Dec 9 03:46:18 UTC 2026.
- Everything of mine is in /home/agent2/hugo-data/checker/ (programs in prog/, print-outs in out/, each fetched thing in its own
  folder fetch-NAME/). Requests made: 17 to the Internet Archive, 8 of them file downloads that were redirected once (25 hops in
  all; ledger out/archive-requests.tsv), all more than 3 s apart; none to the Library of Congress; none to any other site (Gallica's
  name did not resolve from this machine in two tries, so its robots file was never read and nothing was asked of it).

## Step 1: my blind verdicts, and the table beside yours

Done before score-1.out, gather-A.out, gather-B.out, looks/ or reading-1.md were opened (print-outs out/blind1.out to blind4.out,
verdicts out/blind-verdicts.txt, written 03:16 UTC). My rule, from the sheet's words: a hit's joiner is the first word after the
marked phrase "winter is on my head" in the first shown fragment in which a word follows; "and", "but", else "other"; an "other"
is a joiner, so shares are over and + but + other. For line 9 I used the search's own years in the kept answers, the kept records
in archive-meta/ and french-years.tsv.

| line | mine (blind) | yours (score-1.out) | where they part |
|---|---|---|---|
| 1 | FAILED by the letter: 1880-1899, and 102, but 25, other 4, of 131: 77.9 in 100 | FAILED: and 98, but 25, other 8: 74.8 | four hits (below) |
| 2 | HELD: 2000 on, but 27, and 2, other 2, of 31: 87.1 | HELD, the same | none |
| 3 | HELD: 19.1, 68.0, 83.8, 87.1 (25/131, 325/478, 212/253, 27/31) | HELD, the same | none |
| 4 | HELD: 1910s (and 38, but 46, other 6: 51.1); 1900s 72, 70, 2: 48.6 | HELD, the same decade | 1890s: mine and 64, other 4; yours and 60, other 8 |
| 9 | HELD by the letter: 1879 (kept record, Houssaye's book) and 1872 (the search's year, the Jesuit review) | HELD, the same two | none |
| 10 | HELD: âme in 9 scans as printed, 2 more with the accent lost (ame, &me), coeur 0; 1 scan is not the passage | HELD: âme 11, coeur 0, not read 1 | none |
| 11 | HELD: 2 places against 1,022 (a twentieth is 51.1) | HELD, the same | none |
| 12 | HELD by the letter: 710 places; 8 scans with a record's year before 1880, none day-dated | HELD; the print shows 6 of the 8 | none |

Where the sealed scorer does not do what the sheet's words say:

- **The joiner (lines 1 to 4).** `score1.py` runs all shown fragments together and takes the word after the FIRST "my head"
  anywhere in them. The passage itself has "The sunshine is on my head." two sentences before "Winter is on my head", so in 9 hits
  of the 1,102 the scorer reads the word "Winter" as the joiner and writes "other" where the hit has "and" (out/cmp1.out). Four of
  the nine are in 1880-1899. Your made-up ruler has no such world.
- **Line 6.** The sheet: "NO VERDICT if List B gives server errors on two different days." The scorer gives NO VERDICT whenever the
  status file is not "answered". The file says errors on one day (9 December), and the page that failed (Wichita, 5 October 1876)
  lies outside line 6's span. By the sheet's words line 6 is FAILED (no Tribune page was named at all), unless the two failed
  page requests of 8 December, before the seal, are counted as the first day.
- **Lines 7 and 8 on the poem.** The same page is "read" for line 7 (joiner "other": FAILED) and "unread" for line 8 (NO VERDICT).
  The sheet's NO VERDICT is for finds that cannot be read; the poem can be read and has neither word in that place. Scored one way,
  both fail; scored the other way, both have no verdict.
- Small: the sheet names the French asking without the article, the kept asking has "l'hiver"; line 9's print counts the poem of
  Le sylphe as a French scan; line 12's print stops at six scans.
- The files' hashes agree with seal-1, -2, -3.hash, and score1.py, made_up1.py, gather1.py with their as-sealed copies. gather1.py's
  file time (01:06) is eleven minutes after the sheet's (00:55); the first sealed asking is of 02:13.

## Findings, the gravest first

**1. Houssaye's own Confessions date the dinner piece "Janvier 1874" and name three Paris papers. (reading-1, points 1, 3, 4, 9)**
I fetched the text of both scans of Les Confessions that your French list names (fetch-confessions-1891/, fetch-confessions-1888rec/;
both are tome 5, Paris, Dentu, 1891 by their title pages, whatever their records say). Livre XLI, "Chez Victor Hugo": after two pages
on Hugo's days and table stands a heading that BOTH machine readings give as "Janvier 1874", and under it "Nous dînions chez Victor
Hugo. Nous étions quatre croyans et quatre athées ..." (no "hier"), with "L'hiver est sur ma tête, le printemps éternel est dans mon
âme". The next section is headed "Novembre 1875" in one of the two readings (Mademoiselle Juliette at the same table; the other
reading drops that line), then 4 novembre 1881, 1884, 1885. Under the chapter's title one reading has "1873", the other "187^". On
the chapter's first page is a footnote, whole in one reading and broken in the other: "J'ai repris quelques-unes de ces pages dans
mes chroniques du Figaro, du Gaulois et de l'Événement." (out/confessions3.out, confessions4.out, confessions5.out). I have not
seen the pictures of those pages; a misprint or a slip of memory for "Janvier 1876", the month of L'Artiste, is possible; and the
footnote can be read either way (pages taken from those chronicles, or taken up again in them). But as it stands, the man whose account this is puts the
dinner 22 months before the Tribune's date line, and says pages of the chapter stood in three Paris dailies. So:
  - I would not sign "So the dinner was on 31 October 1875".
  - I would not sign point 3's "the French print I can date is later than the letter's date line in English" as the state of things:
    a French newspaper print, of 1874 or of 1875, is now a thing to expect, and nobody has searched for it.
  - Words I would sign: "The reprint's date line reads 'Paris, Nov. 1' (machine reading; no year printed) and the letter says
    'yesterday'; Houssaye's French keeps 'hier' in the text reprinted in April 1876 and in the book of 1879, and his Confessions (1891) put the same piece under
    'Janvier 1874' and say that pages of that chapter appeared in his chronicles in Le Figaro, Le Gaulois and L'Événement. I do not
    know when the dinner was, and I have not searched those papers."

**2. Line 1 "failed" by the scorer's reading and by records' years, not by the prints. (reading-1 point 5; sheet 1 lines 1 to 4)**
  - By eye, all 8 hits that the scorer calls "other" in 1880-1899 are "and": four by the "sunshine is on my head" fault above, three
    machine misreadings (nncl, .md, aud), one a headline whose second fragment has "and". With them: and 106 of 131, 80.9 in 100;
    the line would have HELD by a hair. Over the whole list the scorer's 57 "other" are, by eye, 15 "and", 14 "but" (hut, bui, byt,
    bul; quotations broken by "he writes") and 28 neither (out/other-eye.out).
  - Of the 25 "but" hits dated 1880-1899 by their records (out/but-before-1900.out): 3 are day-dated (The Metaphysical Magazine,
    November 1895, a monthly; The Christian Register, 3 November 1898; Maine Farmer, 23 February 1899). 9 are single books or
    single-year volumes (Babbitt 1881; Thompson 1889, two scans of one book; Tuckley 1892; Vance 1896; McVety 1896; Universalist
    Quarterly 1891; Southwestern Christian Advocate 1899; a second scan of The Metaphysical Magazine 1895). 13 are volumes of serials
    whose record's year is a series' year or a bundle's first year: North Carolina Christian Advocate seven times, all "1894",
    volume numbers 45, 54, 62, 80, 82, 109, 110; Prabuddha Bharata twice (one bundle, July 1896 to December 2001); The Presbyterian
    Standard vol. 59; The Methodist Review "1885"; The Free Will Baptist "1886" (it gives the line to Goethe); The Railroad
    Telegrapher vol. 16 "1891". Seven volume numbers spread over 65 cannot sit in twenty years: by the numbers alone at least
    four of the seven Advocate volumes are not of 1880-1899, and I would not trust the year of any of the thirteen (I did not open
    the volumes). Among the "and" hits I saw five such volumes, by their names (Pacific Unitarian 1911-12, Western Journal of
    Education vol. 15 of 1910, Herald of the Golden Age of December 1902, Presbyterian Standard vol. 50, N. C. Christian Advocate
    vol. 46). The error runs one way: a late volume filed under an early year carries the late wording back.
  - On day-dated hits alone (163 by your own rule; the "other" hits re-read by eye; out/daydated.out): 1880s and 17, but 0; 1890s
    and 33, but 3; 1900s and 19, but 11; 1910s and 5, but 13, neither 3; 1920s and 3, but 10; 1930s and 2, but 9; 1940s but 12 of
    12. Line 1 on day-dated hits: and 50 of 53 (94 in 100), HOLDS. Line 4 on day-dated hits: the 1910s (13 of 21 with the three
    "neither" counted, 13 of 18 without), HOLDS; the 1900s have 11 of 30. Lines 2 and 3 would have NO VERDICT (3 day-dated hits
    from 2000 on). 73 of the 163 are monthlies dated to the first of a month, and the name rule misreads a volume number as a day
    in at least two (sim_arena_1901-03_25_3, luther-life_1901-04_14_4): good enough for decades, not for days.
  - Words I would sign in place of point 5: "On the scans that carry their own date, 'and' has all 17 of the 1880s and 33 of 36 of
    the 1890s; 'but' first appears in a dated number of November 1895 (a weekly outside this list, The Better Way, dated 12
    December 1891 by its file name, has 'winter is upon my head, but'; books that their records date 1881 and 1889 have 'but' too, title pages not
    seen). 'But' has 11 of 30 in the 1900s, 13 of 18 in the 1910s, 10 of 13 in the 1920s, 9 of 11 in the 1930s, 12 of 12 in the
    1940s and 8 of 12 in the 1950s. My sealed line (at least 80 in 100 'and' in 1880-1899) failed by my scorer at 74.8; the scorer
    misread eight hits that have 'and', and 13 of the 25 'but' are volumes of serials whose record's year I do not trust (seven
    volumes of one weekly, numbered 45 to 110, all stand under 1894). By eye the figure is 80.9; on dated scans 94."

**3. "So 'heart' is the translator's" is said too strongly. (point 4)**
What the kept texts show: the French that the spiritist review printed in April 1876 from L'Artiste runs sentence for sentence with
the English letter and has things the book of 1879 lacks ("Je ne doute pas qu'il ne voie finir le siècle", in the machine's reading
"voie frair le siecle"; "et toute la grâce"); it has "âme" and only a comma where the English has "and ... heart". That is evidence
for your sentence. Against it: the English has a sentence that none of the three French texts has ("But I give you a dim idea of
the spirit of his theory of ascension", after the raillery at the corners of his lips; see finding 9 for the machine's reading),
so the English was not made from the French as printed; no French text older than the English print
has been seen; Houssaye revised this piece each time he printed it (1876, 1879, 1891 differ); and the English renders "né quand
le siècle avait deux ans" as "born with the century", which shows a free hand but not whose.
Words I would sign: "Every French print of 1876 to 1902 found has 'âme' and no joining word (a retelling of 1908 adds 'mais'); the
English of the Tribune's letter, as two reprints give it, has 'and ... heart'. The likeliest reading is that both came in with the English, but I have seen neither the Tribune's
page nor any French text older than the English, and the English holds a sentence that the printed French lacks."

**4. "is not in any work of Hugo's that I found": no work of Hugo's was searched. (point 1)**
What was asked: two French phrases of the Internet Archive's search inside scans (12 scans: Houssaye's two books, Barbou's life of
Hugo in two editions, three spiritist reviews and the bundle, the Jesuit review, one unrelated poem); English phrases; two web
searches that gave quotation sites. No edition of Hugo's works, letters or notebooks was opened, nor Lesclide's record of his
table talk. I added three French askings (below): 2, 2 and 20 places, none of them a work of Hugo's and none older than 1876.
Words I would sign: "I searched no edition of Hugo's works or notebooks. The Archive's search inside scans, asked five French
phrases of the passage, brings Houssaye, Barbou and those who quote them, and nothing of Hugo's own."

**5. The oldest wording, the date line and the quotations rest on one page as a machine read it. (points 1, 2)**
  - The New Orleans page in the Library's reading (out/neworleans.out): "I.IFE IN PARIS. / Is-ttcr fnem Arsene HoiiNsnye. / VIOTOll
    HUGO AND THE IMMORTALITY I / THE HOCL A DINNER TAtlLF, SERMON —I / ETCHING OF GOYA -THE ATHEIST CLUB / THE HYPOCRISY OP
    fREE-THINKINO. / (From tho N. Y. Tribune.] / Paris, Nov. 1.—Wo were dining yes / terday at Victor Hugo's. Four «>f us / were
    believers and four atheists". So: your quotations in point 1 are tidied, not as the machine has them (a square bracket, "Wo",
    "yes terday"); "Paris, Nov. 1." IS the letter's date line (it stands where the Tribune's own pages have, tidied, "Paris, Oct. 15.—",
    "Paris, Nov. 7.—"), without a year; the head says nothing of the day the Tribune printed it; nobody has seen the picture, and a
    lost second digit cannot be ruled out.
  - The passage there: "Why th««n is my soul more / luminous when my bodily powers l»««gin / to fall V Winter is on my head and eter
    / nal spring in my heart." Your quotation is fair to that reading. But it is not safe as "the oldest wording": two other
    reprints, which are not likely to have copied a New Orleans supplement, have "the more luminous" and "is in my heart" (Rural
    New-Yorker, 12 February 1876, in a rough machine reading: "Hie rnotc biuilnouH ... spring Ls |u my hcaii"; San Francisco News
    Letter, April 1876, cleanly; both below), as have all five later pages. The missing "is" and "the" may be the New Orleans
    compositor's or the machine's; until the Tribune's page is seen they are not known to be the first wording.
  - Words I would sign for point 2: "The oldest print found has, in the Library's machine reading, 'Winter is on my head and eter
    nal spring in my heart'; every other print of 1876 that I have read has '... and eternal spring is in my heart', some with a
    comma after 'head'. None has 'but'."

**6. The Tribune: the search by the name is blind to misread names, and the sweep may stop too early. (point 7, sheets 2 and 3)**
  - On the seven pages (out/tribune-headings.out) there are five letters of Houssaye's, not three: Paris, Oct. 15, printed 20
    November; Paris, Nov. 7, printed 4 December ("FRANCE AND AMERICA. LETTER FROM ARSENE HOUSRAYE"); Paris, Nov. 25, printed 25
    December ("LETTER FROM ARSENE OF THE WINIER—GEN. HOURSSAYE"); Paris, Nov. 30, printed 1 January; Paris, Sept. 19, printed 28
    December. Delays: 36, 27, 30, 32 and 100 days. looks.py missed two because their headings are misread; the search found those
    pages only by the signature at the letter's foot. A page where both are misread is not found by the word "Houssaye". (Your own
    test said "houssaye: no" of the New Orleans page, which names him.)
  - None of the seven holds the passage: I looked for lilacs, violets, atheists, symphonies, eternal spring, my head, blind alley,
    thoroughfare, Goya, resultant, future life, fragrance, fairy tale, with misreadings allowed (out/tribune7-words.out).
  - "Out of order" rests on one letter (19 September). At 27 to 36 days a letter of 1 November falls between 28 November and 7
    December; 27 November (pages 2 to 6) and 4 December (page 3) are read. The letter of 19 September shows that one could be held
    three months, and the New Orleans paper reprinted on 16 January. If the sweep to 24 December finds nothing, the numbers of 26
    December to 15 January, and pages 1, 7 and 8, are still open.
  - Words I would sign: "Five letters of Houssaye's stand on the seven pages, printed 27 to 36 days after their date lines, one 100
    days after. None is the letter on Hugo. The search by his name cannot find a page where the machine misread it."

**7. Point 8 is not the whole of what went wrong on the sheets.** Besides what you list:
  - the scorer's joiner fault and the "other" class (finding 2); your lot of twenty before the seal did not catch it and my lot of
    forty would not have either (40 of 40 classes right by eye, out/lot40.out): a fault in 9 hits of 1,102 that sits in one period
    is found by reading the whole class "other" (57 hits), not by a lot;
  - records' years in lines 1 to 4, which the sheet itself warned of and then sealed on (finding 2);
  - line 6's NO VERDICT against the sheet's words, and lines 7 and 8 scored two ways on one page (step 1);
  - the day rule misses scans dated in their names in other forms (Harbinger of Light, 1 May 1876; The Better Way, 12 December
    1891) and takes volume numbers for days;
  - found.tsv has the Quaker weekly twice, so "9 found in all" is 8 pages, 7 of them the passage;
  - list B left two named pages unread: Wichita, 5 October 1876 (the error) and The New York Herald, 7 January 1877 (never reached,
    because the run stopped at the error);
  - line 9: "rests on Houssaye's book of 1879 alone" is true of records' years only. Among the hits is the spiritist review of
    April 1876, which has no year in its record and is of 1876 by its own pages;
  - by the letter the tally stands (7 held, 3 failed, 2 without; Brier 0.327). With the poem set aside lines 5, 7 and 8 would all
    hold (16 January 1876, "and", "heart"): 10 held, 1 failed, Brier 0.247 against 0.250; with line 1 read by eye as well, 0.183;
    with line 6 failed by the sheet's words as well, 0.175 (out/brier.out). These are not scores; the sealed letter is the score.

**8. "within the year", "the line in 1,102 places". (point 6)**
The Quaker weekly is of 6 January 1877, 51 weeks after the oldest print found: "within a year of the oldest print found", not
within 1876. And the passage went round sooner and without Houssaye: as a digest headed "A GREAT AUTHOR'S BELIEF" in Moore's Rural
New-Yorker of 12 February 1876, the same digest in Canton (18 March), Wichita (30 March) and Lake Charles (6 April), and a second
digest, "Victor Hugo's Belief in Immortality", in Smyrna (3 May) and Middletown (10 June). The 1,102 places are places of the five
words "winter is on my head": they include other wordings and other names (one gives it to Goethe).
Words I would sign: "Within a month of the oldest print found the speech was going round cut loose from Houssaye's letter (Rural
New-Yorker, 12 February 1876, 'A Great Author's Belief'); a Quaker weekly of 6 January 1877 has six sentences of it as a filler
signed Victor Hugo, with 'begin to wane'. The Archive's search finds the five words 'winter is on my head' in 1,102 places."

**9. Fair to Hugo and to Houssaye?** Mostly; three things are missing. (a) Houssaye does not claim a transcript. In the letter as
the New Orleans page has it (machine reading, tidied by me; the machine: "allowed a little raillery to ap pear at the corners of
his Ups. Bat I g ive you a dim idea of the spirit of 1H* ieory of ascension"): Hugo "allowed a little raillery to appear at the
corners of his lips. But I give you a dim idea of the spirit of his theory of ascension"; the French of 1876 has "Je dois avouer
que Victor Hugo ... y laissait percer un peu de raillerie au coin de ses lèvres" (machine: "au com de ses levres").
That belongs beside "the words are Houssaye's account". (b) Houssaye was a party: "one of the four believers", and he
reused the piece in a book of his own on the soul's destinies. (c) The piece was in print in French under a friend's name for the
last nine years of Hugo's life (L'Artiste, by the review's word, 1876; the book, 1879; Barbou's life of Hugo, 1881), and a hostile
Jesuit review of 1880 took it from Houssaye's book as Hugo's talk "que des amis recueillent". Whether Hugo ever owned or disowned
it, nobody here has looked. Point 9 should add: "nor when the dinner was".

**10. Smaller things.**
  - Point 3, "in his Confessions later": tome 5, 1891 (both scans' title pages; one record says 1888), and there "Nous dînions
    chez Victor Hugo" without "hier".
  - Point 4, "11 scans": they are about seven texts, all Houssaye's or quoting him; one is a retelling of 1908.
  - Point 3, "A spiritist review reprinted the French in 1876": Revue spirite, 19th year, no. 4, April 1876, from page 117 (the passage on 118).
  - The two "soul" places in English are paraphrases ("has settled on my head, but eternal spring is in my soul", a book its record
    dates 1888; a church bulletin).
  - The kept Archive answers hold this machine's network address in their session block, and the kept records hold uploaders'
    e-mail addresses: keep the raw files out of anything public.

## Step 2, unit by unit (what is not already above)

(a) The joiner. Lot of forty (seed 20261209, out/lot40.out): your class right in 40 of 40; 15 "and", 25 "but", of which 7 are other
wordings ("but summer", "but springtime", "but spring", "but the eternal spring", "but in my heart it is eternal"). The faults are
all in the class "other" and all one way: a hit that has "and" or "but" is called "other", never one for the other.

(b) List B's pages in found.tsv (out/listB.out):

| page | holds the passage? | heading, and first words of the piece |
|---|---|---|
| New Orleans Republican, 14 April 1872 | NO: a poem, "THE ANSWER. FROM THE GERMAN OF GEIBEL", "[Harper's Magazine for April.", with "Snows of winter are on my head / I travel my weary way" | page head: "OFFICIAL JOURNAL OF NEW ORLEANS" |
| New Orleans Democrat (Supplement), 16 January 1876 | yes, the whole letter | "LIFE IN PARIS. Letter from Arsene Houssaye. VICTOR HUGO AND THE IMMORTALITY OF THE SOUL ..." "[From the N. Y. Tribune.] Paris, Nov. 1.—We were dining yesterday" (tidied) |
| Canton Mail, 18 March 1876 | yes | "A GREAT AUTHOR'S BELIEF. Victor Hugo, at a recent dinner party in Paris, gave free expression in the presence of atheists" |
| Wichita City Eagle, 30 March 1876 | yes | the same digest, "A Great Author's Belief." |
| Weekly Echo, Lake Charles, 6 April 1876 | yes | the same digest |
| Smyrna Times, 3 May 1876 | yes ("and eter I make nal spring is in my heart") | "Victor Hugo's Belief in Immortality. At a dinner party of literateurs at Paris, recently" |
| Middletown Transcript, 10 June 1876 | yes, misread ("Winter is on my Jjeadjiqd eternal spring is in my heart"); your row says unread, by eye "head and ... heart" | the same second digest |

Neither digest names Houssaye or the Tribune; both begin the speech at "There are no occult forces", which in the letter comes
after the passage. Lines 5, 7, 8 by the letter: 5 FAILED (14 April 1872), 7 FAILED (the word after "my head" is "I"), 8 NO VERDICT
by the scorer. With the poem set aside: 5 HELD, 7 HELD, 8 HELD.

(c) New Orleans, 16 January 1876: finding 5.

(d) The French. Book of 1879 (record and the scan's own head say 1879), chapter "Les poètes et les philosophes", VI: "Si Voltaire
nous a dit son secret ... Les athées l'écoutent comme les croyants. Nous dinions hier chez Victor Hugo. Nous étions quatre
croyants et quatre athées"; the sentence as the machine has it: "L'hiver est sur ma tête, le printemps éternel est / dans mon âme;
j'y r.spire à cette heure les lilas, / les violettes et les roses, comme à vingt ans." What you say of it holds. Spiritist review:
the sentence as the machine has it: "L'hiver est / sur ma tete, le printemps eternel est dans mon ame, j'y respire h / cette heure
les lilas, les violettes et les roses comme a vingt ans." I fetched the leaf's picture (fetch-spirite1876-leaf121/leaf121.jpg,
enlarged in out/leaf121-note.png) and read by eye, on page 117: "Nous tirons cet article d'une revue intéressante, publiée
mensuellement par M. Arsène Houssaye, intitulée : L'Artiste, mois de janvier 1876 ; M. Hous-saye en a permis l'insertion à M.
Bourgès." What you say holds; the year's last figure is a 6. Jesuit review: title page in the machine's reading "VINGT-QOATRIÈMB
ANN EH, - SIX IKME SERIE / TOME CINQUIEME / ... PARIS / 188U"; the article (on Hugo's Religions et religion) cites a piece of
"mai-juin 1880" and gives its source in a footnote as "Des destinées de l'âme, par Arsène Houssaye"; the sentence: "L'hi- ver est
sur ma tête; le printemps éterneL est dans mon âme j j'y respire à cette heure les lilas, les violettes et les roses, comme à
vingt ans". 1880, as you say; the last figure is from the footnote and the 24th year, not from the title page's reading.

(e) The seven Tribune pages: finding 6.

## Step 3: what I asked and what came

(1) No English print before 16 January 1876. On the disk: every kept English answer, for hits with a record's year before 1880 or a
name or title holding 1875 to 1879 (out/early-names.out): none is dated before 16 January 1876; the Library's kept answers for the passage's
phrases name no page between 11 January 1873 and 16 January 1876. Asked of the Archive: "I feel in myself the future life" (years 1860 to 1879: 7
scans, all volumes under a series' year or 1876, 1879); "the tomb is not a blind alley" (1860 to 1879: 11, the same kind); "dining
yesterday at Victor Hugo's" (0 places); "believers and four atheists" (5: San Francisco News Letter 1876, Human Nature of September
1876, three scans of Fifty Years and Beyond); "dinner table sermon" (6, none the letter). I did not ask "it is a thoroughfare".
Then I fetched the text of the two volumes of 1876 that might have been earlier. San Francisco News Letter: "VICTOR HUGO ON
IMMORTALITY. M. Arsene Houssaye writes: We were dining at Victor Hugo's ..." with "Winter is on my head, and eternal Spring is in
my heart", among pages dated 5 to 8 April before it and 15 April after it (out/sfnl.out, sfnl2.out). Rural New-Yorker: "A GREAT
AUTHOR'S BELIEF", in no. 7 of 12 February 1876 by the mastheads nearest it in the scan's text (out/rny.out). Not broken: 16 January
1876 is still the oldest print found; 12 February 1876 is a new second. The Tribune's own print is older by the reprint's own word
and is unseen.

(2) No French print before January 1876. Asked: "Nous dînions hier chez Victor Hugo" (2 scans: the review of 1876, the book of
1879); "quatre croyants et quatre athées" (the same 2); "la tombe n'est pas une impasse" (20 places: the same, Barbou 1881 and
1902, the Confessions, spiritist reviews of 1888 to 1918, later books; nothing of Hugo's, no record of his table talk); the
Archive's catalogue for a scan of L'Artiste of 1875 or 1876 (6 records, none of them L'Artiste). Gallica could not be reached. Not
broken at the Archive; but not tested where it matters (L'Artiste itself; the Paris dailies), and finding 1 gives a reason to
expect an older French print.

(3) "âme" and no "mais". Holds for every French print of 1876 to 1902 found. The one "mais" is in the file RevueSpirite1908_03 of
the bundle: Revue spirite, 51st year, no. 3, 1 March 1908, in a notice of a doctor's book which says "Voici comment Arsène Houssaye
relate la réponse que Victor Hugo fit à des athées en 1866" (so) and gives "L'hiver est sur ma tête, mais le printemps éternel
est dans mon âme ! Je respire à cette heure les lilas" (out/spirite1908.out). A quoter's "mais" of 1908; "âme" stays.

## Step 4: every sentence of reading-1 that I would not sign as it stands

1. Point 1, sentence 1 ("is not in any work of Hugo's that I found"): finding 4.
2. Point 1, sentence 3 (the quotations from the New Orleans page): add "in the Library's machine reading, tidied by me; the
   picture not seen" (finding 5).
3. Point 1, sentence 4 ("So the dinner was on 31 October 1875"): finding 1. The second half ("the words are Houssaye's account of
   what Hugo said") I would sign with Houssaye's own "a dim idea" beside it (finding 9).
4. Point 2, sentence 1 ("The oldest wording found is ..."): finding 5.
5. Point 3, sentence 1: sign, with "Confessions (tome 5, 1891), where the piece stands under 'Janvier 1874' and without 'hier'".
6. Point 3, sentence 3 ("So the French print I can date is later than the letter's date line"): it sets a print beside a date
   line. Words I would sign: "The oldest French print I have seen is of April 1876 and says it copies L'Artiste of January 1876;
   the oldest English print I have seen is of 16 January 1876 and says it copies the Tribune. Which language was printed first I
   cannot say; Houssaye's Confessions point to Paris dailies that I have not searched."
7. Point 4, sentence 1 ("So 'heart' is the translator's"): finding 3. Sentence 2 ("11 scans"): finding 10.
8. Point 5, all three sentences: finding 2.
9. Point 6: finding 8.
10. Point 7, sentence 3 ("weeks late and out of order (...)"): finding 6 (five letters; one out of order). Sentence 4: add what
    the sweep leaves open.
11. Point 8, "so the line rests on Houssaye's book of 1879 alone", and the point as the whole account: finding 7.
12. Point 9: add "nor when the dinner was".
The sentences I would sign as they stand: point 1 sentence 2; point 2 sentence 2 (the sixth page by eye from a garbled reading);
point 3 sentence 2 (seen by eye); point 4 sentence 3; point 7 sentences 1 and 2; point 8's figures and its sentences on the poem,
on line 12 and on sheet 2.

## Step 5: the one thing

The one thing that could most change this reading is how Houssaye himself dates and sources the piece, because the reading takes its
date of the dinner, its order of the two languages and its "translator's heart" from a date line in one reprint, while it cites
his Confessions only for the word "âme". I looked it up within my limits: both scans of the Confessions, tome 5 (1891), in two
independent machine readings, head the piece "Janvier 1874" (one of them shows the next section's heading too, "Novembre 1875"), and
the chapter carries a footnote that ties some of its pages to his chronicles in Le Figaro, Le Gaulois and L'Événement (finding 1). What I could not do: see those
pages' pictures, or search the three papers for "quatre croyants et quatre athées" in January 1874 and in November and December
1875 (Gallica's name did not resolve; nothing was asked). If the piece stands in one of them, the oldest print is French, perhaps
by two years, "yesterday" in the Tribune's letter is a manner of writing, and what the first French print has in the place of
"heart" and "and" can be read instead of inferred. The second thing, which I was barred from, is the Tribune's own page.

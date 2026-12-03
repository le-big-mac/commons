*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

GATHER REPORT

Both tables are written and checked: 25 list entries, 390 rows, 52 rows failing the four-word check. Five entries repeat another entry, so 20 lists are counted once, with 352 rows outside the repeats. By `date -u` the work ran 02:59:30 to 03:15.

Files (all in /home/agent2/quote/gather/):
- pairs.csv
- lists.csv
- build_pairs.py (holds every row, writes both tables, runs the check)
- build.out (the check's printout)

LISTS FOUND (identifier, year, heading, pairs taken / skipped)

On disk already:
- a-dictionary-of-modern-english-usage, 1926, Fowler "MISQUOTATION": 19 / 0
- kingsenglishabr00fowlgoog, 1908 (abridged; first 1906), "We conclude with some misquotations": 19 / 7 (8 common, 11 kind=slip; 7 foreign tags skipped)
- citynewsnotesan02newsgoog#1226, 1879, "Inaccuracy in Quotation", signed F.: 6 / 1
- citynewsnotesan02newsgoog#keyworth, 1879, Thomas Keyworth's reply ("Philosophy of Misquotation"): 13 / 4
- sim_minim_1899-03_6_66, 1899, "Some Everyday Misquotations": 6 / 1
- every-other-sunday_1906-01-14_21_10, 1906, "Popular Misquotations": 16 / 0. REPEAT of the Pall Mall Gazette list of 1900.

Fetched by me:
- southernstar0234eng, 21 July 1900, "Popular Misquotations. From the Pall Mall Gazette": 19 / 0. Fullest copy of that list; the Gazette original was not found.
- sim_academy-and-literature_1900-06-16_58_1467, 1900, selection from the same list: 13 / 0. REPEAT, but it has "Just cause and impediment", which the other copies lack.
- sim_literary-digest_1900-07-21_21_3, 1900, "Some Common Misquotations": 1 / 0. REPEAT of the Academy's 13 (not repeated in pairs.csv) plus its own "to the manor born".
- sim_nature-uk_1925-02-28_115_2887, 1925: 5 / 0. REPEAT: the list Nature reports is The King's English's.
- sim_saturday-review_1931-11-07_8_16, 1931, quoting John o' London's Weekly: 5 / 0
- sim_andover-review-a-religious-and-theological-monthly_1888-08_10_56, 1888, "Current Misquotations", E. A. Meredith: 13 / 22
- sim_mcmillans-magazine_1884-12_51_302, 1884, "Notes on Popular English", the late Isaac Todhunter: 4 / 5
- sim_living-age_1898-08-27_218_2825, 1898, "Popular Misquotations" from the London Standard: 16 / 5
- sim_north-american-review_1890-01_150_1, 1890, "Quotation and Misquotation" (Mathews): 6 / 14
- sim_american-a-national-journal_1890-01-25_19_494, 1890, "Popular Misquotations": 3 / 9. REPEAT (extract of the North American Review piece).
- sim_new-statesman_1924-09-06_23_594, 1924, "A few Common Misquotations": 4 / 0
- sim_american-druggist_1908-08-10_53_3, 1908, "Familiar Misquotations" (Rochester Post-Express): 5 / 3
- sim_the-weekly-review-devoted-to-the-consideration_1919-07-12_1_9, 1919, "Familiar Misquotations", Harry Ayres: 19 / 3 (3 are kind=slip)
- sim_living-age_1927-06-15_332_4308, 1927, "Familiar Misquotations" by D. H., from the Spectator of 23 April 1927: 4 / 8. The Spectator scan itself has its columns interleaved, so the rows cite this reprint.
- IAPSOP-historic_magazine_and_notes_and_queries_v20, 1902, "Frequent Misquotations": 14 / 0. Partly drawn from the Pall Mall Gazette list; kept as its own list.
- the-popular-magazine-v-05-n-06-1906-04, 1906, "Every-day Misquotations": 12 / 0. Same origin, in running prose; kept as its own list.
- lamp00sonsgoog, March 1903, "Quotations Misquoted", R. L. C. White: 113 / 6. By far the largest list.
- sim_living-age_1901-05-25_229_2968, 1901, "Misquotation" (from Literature, London): 41 / 13. 18 of its rows give only the right form.
- mistakeswemakepr00dole, 1898, Dole, The Mistakes We Make, chapter XIII: 14 / 4. Only pp. 181-186 read; pp. 187-203 are unread.

ROWS BY KIND
- All 390 rows: word 218, recast 97, cut 21, other 33, slip 21.
- Without the five repeating entries (352 rows): word 188, recast 91, cut 19, other 33, slip 21.
- wrong_given: yes 280, word 81, no 29.

ROWS THAT FAILED THE CHECK (52)

28 fail because the list gives the right form only by its changed word, and I put it in (the note says "put in by me"):
- King's English: 6373, 6375, 6377, 6379, 6381, 6383, 6385, 6397, 6416, 6429, 6432, 6438
- Nature: 292-295
- Saturday Review 1931: 3499, 3508, 3510
- Lamp: 10251, 10413, 10414, 10460, 10791, 10900, 10911
- Living Age 1901: 7633, 7716

24 fail on OCR or layout:
- Fowler 50301 ("Grecks")
- City News 53467 ("sjB^ainst"), 53504 ("Kosdusko")
- Southern Star 689 ("doublv"), 693 ("marieid"), 697 ("Drop-neth"), 709 ("Ieavee")
- Academy 516 ("Drop" lost)
- Andover 3855 ("Velson")
- Living Age 1898: 9388 (wrong form printed in two pieces), 9599 (lines out of order)
- North American Review 8983 ("Weicome"), 8998 ("degress, and utifully")
- Historic Magazine 9138 ("degress")
- Popular Magazine 24952 (an aside stands inside the saying)
- Lamp 10309 ("chanjje"), 10333 (page break inside), 10450 ("unefiEectual"), 10467 ("lU"), 10482 ("fhat"), 10935 ("ever}* where")
- Living Age 1901: 7582, 7609 ("T" for "I")
- Dole 7022 ("Tvvas")

build.out labels Lamp 10309 and 10450 "constructed"; they are OCR faults and are counted as such here.

SEEN BUT NOT FETCHED OR NOT READ

Fetched, not a list:
- sim_spectator-uk_1896-06-20_76_3547: one pair only (Small/Fine by degrees), in a review of a book of quotations.
- hourswithmenandb00mathrich: two English pairs (pp. 219-220).
- sim_notes-and-queries_1896-12-26_10_261: only a reply about a French tag. The note it answers, "Four Common Misquotations" (8th S. x. 474, R. H. Smith), was not looked up.
- City News replies: [1,242] corrects F.'s own forms (recorded in notes); [1,259], lines 55813-55930, gives four long slips from the Rev. A. B. Cheales's book, not taken.

Not fetched, likely lists:
- north-china-herald-1886.01.06
- chatterbox19240000jers
- la-crosse-tribune-1921-08-18
- xt7bk35mb32k (Hopkinsville Kentuckian 1904)
- coshocton-morning-tribune-1917-01-16
- shanghai-times-1934.09.17
- sim_youths-companion_1903-10-29_77_44
- sim_journal-of-education_1916-02-03_83_5
- a St. Louis Post-Dispatch issue of 17 Feb 1895 (identifier cut short in the output; it is in q-g-misquoted-quotations.json)
- dramaticmusicalc1910hale
- sim_bookman_1907-11_33_194 and sim_bookman_1907-12_33_195 (prize for six familiar misquotations)
- sim_academy-and-literature_1907-01-12_72_1810
- sim_vanity-fair_1927-01_27_5 and answerthisone0000fran (F. P. A.'s questionnaire)
- sim_spectator-uk_1927-04-30_138_5157, _1927-05-07_138_5158, _1927-05-28_138_5161 (letters)
- sim_spectator-uk_1930-01-04_144_5297 (questions with answers)
- sim_saturday-review-uk_the-saturday-review_1926-09-04_142_3697 and _1926-09-25_142_3700
- expository-times_1935-02_46_5 (review of Hesketh Pearson's Common Misquotations, 1934; the book not sought)
- literature01traiuoft
- bookmartamonthl03unkngoog
- lastrambleinclas00platrich (probably classical tags)
- sim_dial_1903-10-16_35_416
- b21522716_0006
- the long runs the-bystander, the-sphere-1930-1964, penny-illustrated-paper

Not fetched, repeats:
- Pall Mall Gazette list: per_juniata-sentinel-and-republican_juniata-sentinel-and-republican_1900-11-14_1, sim_music-magazine-and-musical-courier_1900-08-29_41_1066, GraphiteVol1516, sim_living-age_1901-01-12_228_2949, lynnreviewmonthl11lynn
- Andover: sim_american-a-national-journal_1888-08-18_16_419, sim_friend-a-religious-and-literary-journal_1888-10-27_62_13 and _1888-11-03_62_14
- Macmillan's: sim_living-age_1885-01-17_164_2117, sim_eclectic-magazine-of-foreign-literature_1885-04_41_4, sim_chautauquan_1885-03_5_6, educationalmonth07torouoft
- Ayres: dailycolonist61y200uvic, hamilton-daily-times
- Probably the Lamp: per_star-news_the-morning-star_1903-10-02_73_9
- Probably the London Standard: india.history.resource.19128

Scripture only: sim_friends-review-a-religious-journal_1852-12-04_6_12, sim_friends-intelligencer_1875-01-16_31_47, sim_sunday-school-times_1861-12-07_3_49 and _1877-06-09_19_23, sim_biblical-review_1847-06_3.

The output of the last search (q-g-quotations-misquoted.json) was never read.

SEARCHES AND FETCHES
- 10 searches, files ~/quote-data/fts/q-g-*.json.
- 21 identifiers fetched, all status 200; no 401, 403 or 503.
- No right form was searched and no totals were compared.

THE BRIEF: WRONG OR UNCLEAR
- Fowler: "I will a round unvarnished tale deliver" has no bracket either, so six entries print only the right form. One of them, "Fine by degrees", has its wrong word in the preamble. The preamble also prints "A poor thing, but my own" whole.
- The Andover identifier is the 1888-08 issue (the 1888-07 hit is only a contents line); it fetched at the first try.
- The Saturday Review item is the New York Saturday Review of Literature quoting John o' London's Weekly.
- The Every Other Sunday list of 1906 was already in print in June-July 1900, in a longer form.
- The schema has no column for a right form given only by its changed word; those rows carry "put in by me" in the note and necessarily fail the check.
- Three rows have an empty `right` because the list prints none: Living Age 1927 line 8321, Living Age 1901 line 7508, and none other.
- The City News volume holds two lists, so their list_id carries a suffix (#1226, #keyworth).
- Rows of repeating entries are in pairs.csv; 37 have a note beginning "REPRINT". lists.csv fills reprint_of for the five repeats, the Living Age 1927 copy, and the two partly derived lists.
- kind=other covers the 29 right-only rows and four added-word cases.
- A misspelt name (Benedict/Benedick) was kept as a pair in the Pall Mall Gazette copies but skipped where the London Standard gives it only as a name.

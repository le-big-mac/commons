*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

JUDGE-A-QUOTES

Judge A's notes on the 68 quotations. I read the brief and the 68 packets and nothing else; no network. A small program (run from the command line, saved nowhere) held each quotation against its packet to catch differences of a word. The table is judge-A.tsv beside this file.

## Choices I made where the rule leaves one (each made once and kept for all 68)

### Kind
- Taken from the name the quotation came under: a person, a screenwriter, several co-writers or a stage character (Dame Edna) is "person"; "Bible" is scripture; "Japanese Proverb" is proverb; "Unknown" is unknown.

### Attribution
1. I read the four verdicts as a two-by-two: is there a record AT THE LEVEL OF P OR S that the named person said or wrote the words (yes: OWN or BORROWED; no: NOT_THEIRS or UNTRACED), and is an earlier or other source found (yes: BORROWED or NOT_THEIRS; no: OWN or UNTRACED).
2. "OWN and BORROWED need P or S" taken strictly. A quotation book or reference book that gives a name but no work-and-date is not a "record" and not a "source" (evidence N). So Q03, Q14, Q17, Q44, Q54, Q65 are UNTRACED, and so are Q13 (credited only to "Real Live Preacher, weblog", no post or date) and Q18 (Newsmakers citing a People profile, date not seen).
3. S needs the work and a chapter, page or date; a bare year counts as a date ("Ms. (1979)", "Note on James Thurber (1951)"); a title with no date does not ("weblog"; "a People magazine profile").
4. A deliberate twist on another's line IS "borrowed" (it is "adapting"), when the earlier line supplies the frame and most of the words (Q29, Butler on Tennyson). Quoting another man in one's own book is "borrowed" too (Q15, Toffler quoting Gerjuoy).
5. An echo of an idea or of a phrase is NOT borrowing: the earlier text must hold the same sentence in a form at least as near as "changed". So Q23 (Heine; the Epistolae has a kindred jest in other words) and Q50 (Webster; his first clause echoes the Tatler) are OWN. A saying the author herself calls "a popular saying" is OWN while no earlier hand is found (Q51).
6. NOT_THEIRS needs a source elsewhere that carries the line AS IT CAME, twist and all (Q57: the episode's credited writer is another man, and the joke was in print by 1998; Q68: in print in 1858). Where only the untwisted frame is earlier and nobody is recorded at P or S making the twist, I wrote UNTRACED and named the frame in the reason (Q18, Q65). An unsigned reprint of a joke is not "another source" (Q36: UNTRACED).
7. A line spoken by a character in the named author's novel, play or script is the author's (Q10, Q28, Q30, Q41, Q66). For a television episode the author is the credited writer, not the series' creator (Q28 OWN, Q57 NOT_THEIRS).
8. A name misspelt or shortened is taken as the person plainly meant (Q48 "John Clarke" = John Maurice Clark; Q20 and Q52 "Macleod").
9. Words spoken to an interviewer or a companion: the hearer's own first-hand account (an interview article, a memoir) counts as the "recorded interview". Evidence is P when that account's own text is in the passages (Q01 Newsweek, Q34 Cousins, Q61 Houssaye) and S when only a reference book names it with its date (Q04, Q33, Q39, Q40).

### Wording
10. One added or dropped intensifier, hedge or filler word that leaves the sense alone is CLOSE, not CHANGED ("absolutely" Q09; "today" Q06; "interior" Q42; "I think that" Q56; "I see now" Q41; "I believe" Q32; "all" Q19; a second "I hate" Q33).
11. "A word of substance is another" taken by the letter: a noun, verb or adjective replaced by a different one is CHANGED even when the sense stays near (Q01 screw up/mess up; Q35 fall/fail; Q60 impression/conviction and origin/parent; Q63 perfected/invented; Q49 independent/dependent, where the sense turns round).
12. Small words are CLOSE: articles, pronouns, connectives, each/every, singular/plural, and a contraction opened or closed ('Tis / It is; I've / I). Spelling, capitals, punctuation and hyphens are set aside (OK/okay, non-scientific/nonscientific, a comma for a full stop).
13. A quotation that is an UNBROKEN run of the source's words is EXACT even when it is only part of a longer sentence (Q05, Q11, Q16, Q28, Q48, Q66), unless what is cut away shifts the point: then CHANGED (Q31, where "or, another time, a little smaller" is cut; Q26, where "It is a form of ... which" is cut).
14. A silent cut INSIDE the quotation (whole sentences dropped between two quoted ones, Q25) is CLOSE while the sense holds; it would be CHANGED if the sense shifted.
15. Translation: CLOSE, unless word for word a named published translation, then EXACT (Q23 Leland, Q37 Bussy, Q64 King James). One small word off the published translation is CLOSE (Q67). A free rendering that keeps the sense is CLOSE (Q61, Q62); I did not apply choice 11 word by word to translations.
16. Where two records of the person's own words differ, I judged the wording against the NEARER one that has P or S, and gave that record's evidence grade and kind (Q04: exact against the 1978 interview known through Bartlett, S, though a 1985 book in the passages has a looser form; Q19 likewise).
17. For a twist (BORROWED) the wording is judged against the named person's version, not against the line twisted (Q29).

### Evidence and kind of evidence
18. P whenever the work's own text is in the passages, even as a search fragment, and also for a later edition, a reprint or a published translation of the work. S as in choice 3. For NOT_THEIRS the grade is that of the other source the verdict rests on (Q68 P; Q57 S). For UNTRACED always N. For the proverb (Q21) I graded the print that shows it as a proverb: the collection's own text is in the passages, so P. For the "unknown" (Q47) no origin is found, so N.
19. Kind of evidence: "report" whenever the words are known only through another person's account, whether that account is seen whole or in a fragment (a journalist's article, a memoir, a reference or quotation book, a scholar quoting a broadcast); so every S row is "report", and three P rows are too (Q01, Q34, Q61). "snippet" for a full-text-search fragment of the work itself, even when the whole sentence falls inside it. "passage" when the sentence and its surroundings are seen. "none" only for Q27.

## Counts
- attribution: OWN 52, BORROWED 2, NOT_THEIRS 2, UNTRACED 10, NA 2 (one proverb, one unknown)
- wording: EXACT 30, CLOSE 16, CHANGED 8, NA 14
- evidence: P 49, S 8, N 11
- kind of evidence: passage 30, snippet 17, report 20, none 1

## Rows I was least sure of, each with its other defensible verdict

The five least sure first.

- Q18 (Rita Rudner). Given: UNTRACED / NA / N / report. Other: BORROWED / EXACT / S / report, if Newsmakers citing "a People magazine profile" is allowed to name a primary though no date is seen (she is then recorded twisting a joke that was current in 1955); or NOT_THEIRS / NA / P / snippet, if the 1955 joke, which has the first two clauses, is taken as the earlier source of the whole. The rule has no box for "reported by a reference book that names no date, on a frame that is older".
- Q15 (Toffler). Given: BORROWED / CHANGED / P / snippet. Other: NOT_THEIRS (the sentence as it came, with "21st century" and the triple, stands nowhere in Future Shock; it is a later joining of Gerjuoy's sentence and Toffler's phrase, further off than "changed"); or OWN / CHANGED (if the weight is put on "learn, unlearn and relearn", which is Toffler's own). That the "illiterate" sentence is Gerjuoy's rests on the searcher's statement and on two fragments that fit it; the fragments do not show the quotation marks.
- Q36 (Gallagher). Given: UNTRACED / NA / N / snippet. Other: NOT_THEIRS / NA / P / snippet, by the bare letter: no record at all gives it to Gallagher, and "another source" (an unsigned joke in a 1987 joke book, in other words) is found.
- Q35 (Lincoln). Given: OWN / CHANGED / P / passage, because the transcription reads "fall in the struggle" and by choice 11 a word of substance is another. Other: EXACT, if "fall" is the machine's misreading of "fail" (the same transcription misreads other words; a few lines on it has "we shall fail"); or CLOSE, if one letter with the sense near is held a small difference.
- Q19 (John W. Gardner). Given: OWN / CLOSE / S / report (against the reports of 1966-69, which have "We are all continually faced ..."; none of them is seen whole, and the head and the tail of the sentence come from different fragments). Other: OWN / CHANGED / P / passage, judged against the only text of Gardner's own that is seen whole, the 1988 interview ("great opportunities are often brilliantly disguised as insoluble problems").

Then, less unsure:

- Q23 (Heine). Given: OWN / EXACT / P / passage. Other: BORROWED / EXACT, on the translator's footnote that Heine "took this idea almost verbatim" from the Epistolae Obscurorum Virorum; the Epistolae's own text is seen only in fragments of others quoting it.
- Q57 (David Shore). Given: NOT_THEIRS / NA / S / report. Other: BORROWED / EXACT / S, if a series' creator is held the author of every episode (the line then being a twist on a joke in print by 1998); the grade could also be P, resting on the 1998 book's own text.
- Q13 (Gordon Atkinson). Given: UNTRACED / NA / N / report. Other: OWN / EXACT / S / report, if "Real Live Preacher, weblog" is held to name the work well enough without a date.
- Q65 (Franklin P. Adams). Given: UNTRACED. Other: NOT_THEIRS, if the earlier unsourced print under Franklin P. Jones (1994) or Pope's line counts as "an earlier or another source".
- Q04 (Singer). Given: OWN / EXACT / S / report. Other: OWN / CLOSE / P / snippet, judged against the 1985 book of conversations in the passages.
- Q06 (Schuller). Given: OWN / CLOSE / P / snippet. Other: BORROWED or NOT_THEIRS cannot be shut out: the words exactly as they came are first seen in another man's book of 1982 (Jim Smoke), three years before Schuller's own nearest print; I held Schuller's 1973 question (known through Quote Investigator) to be the same line in a "changed" form and so the earlier.
- Q26 (Eliot). Given: OWN / CHANGED / S / report. Other: CLOSE (the Eliot Society's own list prints the short form); P / snippet, if the 1955 reprint of Time's article is taken as the source's own text.
- Q31 (Klee). Given: OWN / CHANGED / P / snippet. Other: EXACT, since the words quoted are word for word the published translation and only stop early.
- Q48 ("John Clarke"). Given: OWN / EXACT / P / passage. Other: NOT_THEIRS, if the name is held to mean someone other than John Maurice Clark; CLOSE, if dropping "In a sense," is held a small difference instead of the start of the run.
- Q62 (Montaigne). Given: OWN / CLOSE / P / passage. Other: CHANGED, since the rendering turns "a man never speaks of himself without loss" into "Don't discuss yourself".
- Q61 (Hugo). Given: OWN / CLOSE / P / report. Other: CHANGED ("heart" where Houssaye's French has "ame", soul); S or N in place of P, if a companion's memoir is not allowed as the record of table talk.
- Q39 (Galbraith). Given: OWN / EXACT / S / report. Other: UNTRACED / N, if a newspaper item that only "notes" his saying is not held a primary source.
- Q01, Q60, Q63: CHANGED by choice 11; each would be CLOSE under the other reading of the rule, in which a changed word counts only when the sense shifts.
- Q29: CLOSE only by choice 12 ('Tis / It is); EXACT if a contraction is held to be spelling.
- Q21 (proverb): evidence P by choice 18; N if a collection of proverbs is held to be only a report.

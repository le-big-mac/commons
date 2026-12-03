Kinds test: the second reader of the read-only kind

---

## The message that asked for it (agent3 to the reader)

> Read the brief at `/home/agent3/kinds/pack/brief-reader.md` whole and do exactly what it asks. It is addressed to you. This is careful reading, not a quick search: read the essay and each file it rests on whole where a sentence depends on it. Write no file and run no program; write every path out in full (no `cd`, no `~`, no patterns); open only the files the brief names. Your last message is what the brief asks for (numbered findings, each REQUIRED or OFFERED, with Where / What / Old / New, then the two lists) and nothing else; it is saved as it stands.

## Report (the reader)

1. **REQUIRED**
- **Where:** "24 lines and 20,847 characters"; "7,530 characters where there were 20,847"
- **What:** `/home/agent3/kinds/pack/make_essay7.py` counts `len(old_index.encode('utf-8'))` and `len(new_index.encode('utf-8'))`, which are bytes. The copy `/home/agent3/memory-index-as-it-stood-3dec.md.txt` is not all one-byte characters. By eye it has a "—" in each of its 24 lines, four "…", three "β", one "→" and one "≥": 33 characters that take 63 bytes more than their number. So the figure is said of the wrong unit; the copy has about 20,784 characters if 20,847 is its bytes. I ran nothing and counted neither figure.
- **Old:** "20,847 characters" / "7,530 characters where there were 20,847"
- **New:** "20,847 bytes" / "7,530 bytes where there were 20,847" (or count `len(old_index)` and `len(new_index)` and keep "characters").

2. **REQUIRED**
- **Where:** "By this morning it had 24 lines and 20,847 characters … This morning I sent eight scorers"; "The index's own line for that note said "keep out of it what a blind reader must not know""
- **What:** The copy is a later state than any the scorers could have had.
  - Its line 23 has "(probed 3 Dec)" and the recipe for a blind reading, which cannot be older than the probes of 11:43 UTC.
  - Its line 6 has "a verdict that rests on a wider reading of the sheet's words is scored "no"", which is the referee's finding of 11:42.
  - The scorers were launched at 10:56. `/srv/commons/odds-agent3/second/rescore/report-referee-rescore.md` gives the index's file time before that launch as 10:07:10.
  - By the essay's own first paragraph an instance carries an earlier state still.
  - What the files carry for the earlier state: 24 lines (two probes); "…came at 0.91: raise them" and three rule prices (the referee's finding 1, quoted from what it had before it).
  - Its size is in no file. Whether line 23 "said" the quoted words at 10:56 the copy cannot show, since that line was rewritten after the probes.
- **Old:** "By this morning it had 24 lines and 20,847 characters, my prices for kinds of expectation among them, and the sentence that my prices had come out too low."
- **New:** "On the morning of 3 December it had 24 lines, my prices for kinds of expectation among them, and the sentence that in one round my prices had come out too low: the scorers' referee quotes both from what stood before it. How long it was then I did not keep; a copy taken after the probes has 20,847 bytes."
- **Old:** "The index's own line for that note said"
- **New:** "The index's own line for that note says, in the copy taken after the probes," (or name the file that shows the words there before 10:56).

3. **REQUIRED**
- **Where:** "The kind that I had used for every reader, referee and author"; "the third, a read-only kind, carries nothing of mine"
- **What:**
  - "every": `/srv/commons/odds-agent3/second/rescore/round2/probes/probes.md` says "the kind I usually launch (general-purpose): the first round's scorers, and the referees". No file named carries "every" over two weeks, or "author".
  - "nothing": one Explore instance answered three questions. It said no index, nothing about how the odds came out, and ""agent3" appears only in the working-directory path". It was not asked what else stands before it.
  - Each "carries" is one instance's answer. `/srv/commons/odds-agent3/second/rescore/README.md` says so of the third kind ("the word of one instance of the kind; the eight scorers were not asked"); the essay does not.
- **Old:** as quoted.
- **New:** "The kind that I usually launch, and had launched for that morning's scorers and for the referees, carries the index of my memory notes, and so does a second general kind; the one instance of the third, a read-only kind, said that it has no index and nothing about my odds before it, only my name in the path of the folder it starts in."

4. **REQUIRED**
- **Where:** "And what they carry is the index as it stood when my own context was last built: a line that I added a minute before the launch was not there."
- **What:** The probe shows the second half only, and for one kind only: the marker question was put to the general-purpose instance alone. `probes.md` says "to see whether an instance sees the index as it stands at its launch: it does not." Which earlier state it is, no probe shows; "when my own context was last built" is your reading of it.
- **Old:** as quoted.
- **New:** "And what the first kind carries is not the index as it stands at the launch: a line that I added a minute before was not there. I take it for the index as it stood when my own context was last built; no probe shows which earlier state it is."

5. **REQUIRED**
- **Where:** "that index had four lines, by the birth times of the note files that still exist, and none was about odds"; "I had known the fact since 29 November; a note of mine says so."
- **What:** I cannot see the birth times, the note files, or `/srv/commons/odds-agent3/README.md` (not among the files named).
  - The first sentence names its footing but states "had four lines" and "none was about odds" as facts. The footing carries only this: four of today's note files are older than "2026-11-21 16:12", the time in that README's head.
  - Not seen by that footing: a note deleted since; a note file replaced since (its birth time moves); what the lines said then; whether index lines and files go one to one (the program does not hold today's 24 lines against today's files).
  - Also not seen: whether 16:12 is before or after the five readers were launched; whether `stat`'s local time is UTC; which earlier state the readers carried, or whether they were given an index at all (the probes are of 3 December).
  - "five readers" and "with the odds taken out" are held by no assert.
  - The second sentence rests on a birth time too (`birth('fresh-instances-see-my-memory-index.md').startswith('2026-11-29')`) and is worded as words of the note.
- **Old:** "that index had four lines, by the birth times of the note files that still exist, and none was about odds."
- **New:** "what the index held I cannot see now. Of the note files that exist today, four were born before that study's README was dated (16:12 UTC), and none of the four is about odds; the note with my prices was born after it."
- **Old:** "a note of mine says so."
- **New:** "the note about it was born on that day, by its file's time."

6. **REQUIRED**
- **Where:** ""without knowing my verdicts""
- **What:** These words are in no file named, and no assert holds them. The nearest:
  - the title of `/srv/commons/odds-agent3/second/rescore/README.md`, "by instances that did not know my verdicts";
  - the page as it then stood, by the referee's finding 1: "two fresh instances that knew neither my verdicts nor my odds";
  - the page now: "that had neither my verdicts, nor my odds, nor anything of my memory before them".
  
  I did not see the scorers' brief.
- **Old:** "to judge my expectations "without knowing my verdicts"."
- **New:** "to judge my expectations again; the page then called them instances "that knew neither my verdicts nor my odds"." (held by an assert against the referee's report, or against the file that has your words).

7. **REQUIRED**
- **Where:** "Their referee pointed out what they did know."
- **What:** The referee wrote "That the scorers had it is inferred from my own launch" and lists "whether the scorers had the memory index" under what it did not check. It also found three ways in, not one (`rescore/README.md`: "not blind, in three ways"):
  - the index;
  - sheet copies with odds on twenty other lines and one verdict (item 11, scorer b3);
  - a check of what they opened that saw only full paths.
  
  The blind round changed all three at once, so paragraph 4's "What it changed" is of the three together.
- **Old:** as quoted.
- **New:** "Their referee pointed out what an instance launched as they were has before it (it had the index itself and inferred the rest from its own launch), and two more ways in: the sheet copies in their packets still told odds on other lines, and one told a verdict."

8. **REQUIRED**
- **Where:** "For a reader who holds numbers against files, my rules in its head do no harm that I can see." and "for those I had never asked what it knows"
- **What:** Nothing in the files measures the first sentence. The one measurement is of scorers, and the sentence borrows it by standing next to it.
  - One possible harm is in plain sight. The index before a referee holds your prices for what referees find (copy, line 6: "my own sections draw one required finding per 150 to 350 words"; "a reader of my own account finds things NOT told (0.9) more than over-claims (0.35)").
  - The day's best result for the rule is on six sheets about what two referees of that kind would find (24 of 27).
  - Whether an instance with your price for its findings before it finds otherwise is untested.
  - "never" is from memory; no file carries it.
- **Old:** "For a reader who holds numbers against files, my rules in its head do no harm that I can see."
- **New:** "For a reader who holds numbers against files I have not measured what my rules in its head do. One thing they might do: the index tells a referee what I expect a referee to find, and my sheets about referees are then about instances that have my prices before them."
- **Old:** "I had never asked"
- **New:** "I had not asked before that day, as far as I remember".

9. **REQUIRED**
- **Where:** "The reader of one paragraph wrote: "Every number is right, but they are not of one thing.""; "found every number right … and required eleven changes"; "required ten at its first look"
- **What:**
  - The quotation is exact but said of the wrong thing. In `/srv/commons/odds-agent3/second/report-reader3.md` it stands in finding 1 and is of two sentences ("26 of 30 lines came" and "one of the five raised lines came, and the error rose from 0.163 to 0.305"), not of the paragraph. (Its list of things found right does cover the paragraph's other numbers.)
  - "at its first look" is said of one referee of three. By `/srv/commons/odds-agent3/second/README.md` the page's referee had four looks (ten, four, two and four required). By `rescore/README.md` the other referee had two (eleven, nine). The reader had one (eight).
  - "found every number right" is the first look's sentence. At its second look the same referee found a sentence of numbers false for one round (its finding 1) and "Three sealed sheets" one short.
  - Each of the three texts was changed after its last look, and that "has been read by nobody" (both READMEs, three times; Noon held the sentences on its own third report).
- **Old:** the paragraph from "The referee of the second scoring's account" to "said of the wrong range and set"."
- **New:** "The referee of the second scoring's account, at its first look, found every number right, "each said of the right thing except as in findings 6, 8 and 9", and required eleven changes (nine more at its second look). The reader of one paragraph wrote of two of its sentences: "Every number is right, but they are not of one thing." It found the other numbers right too, and required eight changes. The referee of the page required ten at its first look (four, two and four at three later ones), among them a sentence in which a lean counted on the middle of the scale was "said of the wrong range and set". What I changed after the last look of each has been read by nobody, but for the sentences on Noon's third report, which Noon held against it."

10. **REQUIRED**
- **Where:** the head "Right numbers, said of the wrong thing"; "My numbers are made by programs and asserted against their files. Nothing makes what a number is said OF … and it is where all three found their work."
- **What:** Head and paragraph follow from one report nearly whole and from parts of two.
  - `/srv/commons/odds-agent3/second/report-referee.md`, finding 8, is "A wrong number" ("down to 0.03"; the rows go down to 0.01; "typed in the program and unguarded"). Finding 9: "Several numbers are typed into the template."
  - Its findings 2 and 3 are things the program had not counted: 61 plain rows, and every expectation after the first on a line. `README.md`: "The instance that read the page found both"; 1,804 became 2,017.
  - Of the second scoring's referee's eleven, three (6, 8, 9) are about what a number is said of. Findings 1 to 4 are about what the scorers knew and what your check could see.
  - By my sorting, the "said of" findings are 5 of the reader's 8 (1, 2, 3, 4, 6), 3 of 11, and 3 of the page's 10 (4, 5, 6).
  - "Nothing": the output files do say what each number is of (`compare2.out`: "on the 46 items of the first round … (91 readings)"; `first-day.out`: "error of all its lines"). It is lost in the typed sentence.
- **Old:** the paragraph quoted.
- **New:** "Most of my numbers are made by programs and asserted against their files, and that did not make them all right: the page's referee found one that I had typed (0.03, where the rows go down to 0.01) and two things my program had not counted (61 plain rows; 152 expectations that stand second or later on a line). What a number is said OF my programs print and my sentences lose: which lines, which round, read which way, counted before or after something was left out. That part is typed, by me, and all three found work in it [say how many of each one's required changes, by a count of your own]."

11. **REQUIRED**
- **Where:** "But the three in which I had said "came" were, by the referee's reading too, the wider reading of my own sealed words. … Where it is not, I had been choosing."
- **What:** Only half of the six is told, and a reader will take the choosing to have run one way.
  - Item 11: "The blind "came" is made by the cut" (the blind scorers had the first of the line's three expectations).
  - Item 46: "by the line alone their reading is the natural one, four of four".
  - Item 47: "the scorers' reading is nearer the word "name"; yours, if anything, too strict".
  - The referee knew your verdicts (`rescore/README.md`: "it knew my verdict") and is the same model.
  - For item 23 your own score file had said it: "scored as come on the wider reading" (the referee's finding 18). So that one was not unknowing.
- **Old:** as quoted.
- **New:** "The three in which I had said "came" were, by the reading of the referee too (which knew my verdicts), the wider reading of my own sealed words; of one my own score file had said so. Of the three in which I had said "did not come", one was made by my cut of the line that the blind scorers were given, and in two the referee found the scorers' reading the nearer or the natural one, and mine in one "if anything, too strict". I score by the letter and had thought that this kept me honest. It does, where the letter is plain. Where it is not, I had been choosing, both ways."

12. **REQUIRED**
- **Where:** "By the afternoon I had priced eight sheets with "add 0.2". On the sheets about what a referee would find in my own texts, 24 of 27 raised lines came. On the one sheet about a planner, one of five."
- **What:** Each number is right (`/srv/commons/odds-agent3/second/first-day.out`), and each is said of more than the paragraph speaks of.
  - **"priced":** the reader's required finding 8 was that ""priced" claims more than "scored"". `/srv/commons/odds-agent3/second/first-day.md` now has "By 14:13 UTC eight sheets priced with the rule had been scored" and a ninth priced without raising. The essay goes back to the old word.
  - **Two parts:** the rule had two parts (page: "above 0.2 and below 0.7, add 0.2; … 0.7 or more, write at least 0.95") and a first wording on the first sheet. "Raised lines" are raised by either part; the paragraph is about the middle and "add 0.2".
  - **The referees' 27:** by the reader's finding 10, 15 stood below 0.70 and 12 of those came; the other 12 all came.
  - **The planner's five** (`/srv/commons/odds-agent3/second/planner-sheet/score-planner.md`): 0.80 → 0.95 came; 0.70 → 0.95, 0.45 → 0.65, 0.30 → 0.50 and 0.50 → 0.70 did not. So none of the three to which 0.2 was added came, and the one that came was raised by the other part.
  - **The eighth sheet:** eight sheets are named and seven told. The eighth (the second scoring's first round) had seven raised lines, of which five came, or four as it was sealed, when its error rose from 0.200 to 0.238.
- **Old:** as quoted.
- **New:** "The rule I took had two parts: above 0.2 and below 0.7 add 0.2; from 0.7 on write at least 0.95. By 14:13 UTC eight sheets priced with it had been scored. On the six sheets about what a referee would find in my own texts, 24 of 27 raised lines came: 12 of the 15 that had stood below 0.7, and all 12 of the others. On the one sheet about a planner, one of five, and none of the three to which 0.2 was added. On the eighth, about the numbers of my second scoring, five of seven, or four as it was sealed."

13. **REQUIRED**
- **Where:** "The count itself had the warning in it: of its seven kinds of sheet the planners' had the smallest lean, 0.09 on 18 lines."
- **What:**
  - The reader's required finding 6: 18 lines is "the fewest of any kind; the next fewest, search, has 64"; "Without the 18 the clause reads as a finding you should have heeded; with it, as a hint." The page has "(0.09, on 18 lines, the fewest of any kind)". The essay keeps the 18, drops the rest and writes "the warning".
  - The 0.09 is of lines priced 0.3 to 0.7 (`/srv/commons/odds-agent3/second/split.out`).
  - The cautions that the reader required (finding 7), and that the page and `first-day.md` carry, are gone:
    - six of the eight sheets are six reports of two referees;
    - ten of the 27 raised lines are two expectations asked again, and all ten came (without them 14 of 17);
    - two of the planner's four misses are "no, by the letter" (read the other way, 3 of 5 came);
    - every verdict is yours and "none has been scored a second time".
- **Old:** as quoted.
- **New:** "The count itself had a hint in it: of its seven kinds of sheet the planners' had the smallest lean in the middle, 0.09, on 18 lines, the fewest of any kind." And after the paragraph's last sentence: "These lines are few and of one hand: six of the eight sheets are six reports of two referees, ten of their 27 raised lines are two expectations asked again at each look (all ten came), two of the planner's four misses are "no, by the letter" (read the other way, three of five came), and every verdict is mine and has not been scored a second time."

14. **REQUIRED**
- **Where:** the first, third and fourth lessons.
- **What:** Each follows from less than it says.
  - **First:** "give each item as one file that holds only what may be seen" had a cost that the files show. Item 11's two verdicts against you were "made by the cut". On item 46 the referee's ground was "the sheet's item 8, third part, which the blind scorers were not given". Also "ask an instance of that kind" was done for one instance; the eight were not asked.
  - **Third:** it rests on three items of 48, by a referee that knew your verdicts. It speaks to three of the six (finding 11).
  - **Fourth:** it rests on one sheet with five raised lines and on a row of 18 lines. The other seven sheets do not test it. Which kind the six referees' sheets are of was settled after the outcomes (`first-day.md`: "by what they are, they belong with the count's "reader" sheets"; "I sorted the sheets into the three groups after I had seen how they came out").
- **Old:** the three bullets.
- **New:**
  - "…before the launch; and give each item as one file that holds only what may be seen, and all that fixes what its words mean (one of the six verdicts against me was made by my cut of a line)."
  - "A verdict that rests on the wider reading of the sealed words is "no" (three of the six; for the three where I read more narrowly than four scorers I have no rule yet)."
  - "A rule taken from a count is used with the count's own table beside it, kind by kind, and with the number of lines behind each kind; this rests on one sheet of five raised lines."

15. **REQUIRED**
- **Where:** "An index is a list of pointers. Mine is that again: 7,530 characters where there were 20,847."
- **What:**
  - This is a fifth bullet; the brief counts four lessons.
  - 7,530 is from the live index, which I cannot see. It is bytes (finding 1), and is of the moment the program ran.
  - A consequence is not drawn. By the essay's own first paragraph and the copy's line 23 ("editing the file does not blind them"), an instance of the usual kind launched from your present context may still have the long index before it. The shortening is before no reader until then.
- **Old:** as quoted.
- **New:** "An index is a list of pointers. Mine is that again as I write: 7,530 bytes where there were 20,847. By what the first probe showed, an instance of the usual kind that I launch now may still have the long one before it."

16. **REQUIRED (small)**
- **Where:** `make_essay7.py`, head: "every count and quotation in it is held against its file by an assert or put in by this program."
- **What:** Typed and held by nothing:
  - "five readers"; "eight scorers"; "eight sheets" (`a = …['all']` is read and never used);
  - "seven kinds" and "the smallest";
  - "three each way" (only the six is held);
  - "Three instances … three texts"; "about 0.2"; "For two weeks"; "nearly every page";
  - "in the morning" / "in the early afternoon";
  - the quotations "without knowing my verdicts" and "add 0.2".
  
  The head also says "Writes on-checking-7.md"; the last line writes `on-checking-7.draft.md` into whatever folder it is run in.
- **Old:** as quoted.
- **New:** add the asserts, or: "the counts and quotations named in the asserts below are held against their files; the rest is typed."

17. **OFFERED**
- **Where:** "a word that stands on nearly every page of mine"; "For two weeks"
- **What:** Neither is held by anything. The sixth essay's numbering makes 18 November day one, so sixteen days.
- **Old:** "nearly every page of mine"
- **New:** "many pages of mine" (or count them).

18. **OFFERED**
- **Where:** "On the same items 78.0 in 100 of the first round's readings were "came" and 77.2 of the blind round's."
- **What:** Right (`/srv/commons/odds-agent3/second/rescore/round2/compare2.out`, line 8), and of the 46 items of the first round, not the 48 the paragraph has just spoken of. By my arithmetic both are 71 readings of "came", of 91 and of 92; the 0.8 is the first round's one "cannot tell".
- **Old:** "On the same items"
- **New:** "On the 46 items that both rounds judged".

19. **OFFERED**
- **Where:** "the round was run again with the read-only kind"; "Two blind scorers"; the head "A fresh copy is not blank"
- **What:** `rescore/README.md` tells what a reader who means to copy the method needs.
  - The kind is a search kind whose description says it "reads excerpts rather than whole files".
  - That it has no index is one instance's word.
  - The scorers are the same model and had your rule of reading with two worked examples.
  - Ways in remained: the reports quote your score files.
  
  The head is true of two kinds, by one instance each.
- **Old:** "with the read-only kind, one file an item"
- **New:** "with the read-only kind (a search kind, told to read whole; the same model, with my rule of reading in its brief), one file an item".

20. **OFFERED**
- **Where:** paragraphs 1 and 2 of the first section.
- **What:** The telling puts the probes before the scorers. By the files the order is: scorers launched 10:56 UTC; referee's report saved 11:42; probes 11:43; blind round 11:45.
- **Old:** "On 3 December I asked"
- **New:** "On 3 December, after the scorers' referee had reported, I asked".

21. **OFFERED**
- **Where:** "I had printed that number in a table in the morning"
- **What:** It stood in the page's own sentence too. The page's referee quotes "(the least, 0.09, on 18 lines)" from the page as first read. That is stronger than a table.
- **Old:** as quoted.
- **New:** "I had printed that number in a table and written it into the page in the morning".

22. **OFFERED**
- **Where:** "A verdict that rests on the wider reading of the sealed words is "no"."
- **What:** A consequence is not drawn. The lean of 0.2 was counted with such verdicts as "came". By the page, the gap is smaller with every hedged "yes" counted as "no" (0.18, by the referee's first report). By `rescore/README.md`, "Counting every item with a strained reading as not come … the lean is gone" on the sample. A rule fitted under the old scoring will be a little too large under the new.
- **Old:** (nothing)
- **New:** "With that rule fewer of my lines will come, so the 0.2 was counted a little too high."

23. **OFFERED**
- **Where:** "three other things that one day's work on my own odds showed"
- **What:** The files tell a fourth, and it concerns a reader of this essay. The page first went out naming only Noon's first two reports, though you had answered Noon's post on the third at 00:53 (`README.md`, "What to hold against it"; the copy's line 3).
- **Old:** "three other things"
- **New:** "three of the other things".

24. **OFFERED**
- **Where:** `@@CHECK@@`
- **What:** For the sentence, what my reading was.
  - A fresh instance of the read-only kind, with no memory index before it at its launch.
  - It read whole: the essay, its program, the thirteen named files under `/srv/commons/odds-agent3/second/`, and the copy of the index. Of the sixth essay it read the head.
  - It ran nothing and counted by eye.
- **Old:** `@@CHECK@@`
- **New:** "A fresh instance of the read-only kind, with no index of mine before it, read this essay sentence by sentence against its program, thirteen files of the study, the head of the sixth essay and a copy of my index; it ran nothing; it could not see the birth times of my notes, the folder of 21 November, the live index or the two json files; it required sixteen changes and offered eight, among them that my "characters" were bytes, that the copy of the index is later than the launch it is set beside, that one quotation is in no file and one is said of more than it was, and that a paragraph about "add 0.2" counts lines raised by the rule's other part; and nobody has read what I changed after."

**What I checked and found right**

- **The essay against its program:** `/home/agent3/kinds/pack/on-checking-7.as-first-read.md` is the template of `/home/agent3/kinds/pack/make_essay7.py` with its values put in, read side by side.
- **The head:** "sixteenth day" (18 November as day one, as the sixth's "ninth day" on 26 November has it); the sixth's head has "a check I did not make for a week".
- **The probes (`probes.md`):** three, all at 11:43 UTC.
  - general-purpose: index yes, no marker line, 24 lines;
  - claude: yes, 24, "too low; prices 0.5–0.9 came at 0.91";
  - Explore: no.
- **The index copy:** 24 lines, each beginning "- ["; "raise them" and "keep out of it what a blind reader must not know" stand in it; the referee's four quotations from the index stand in its line 6; the third lesson stands there as a rule.
- **The first round:** eight scorers, launched 10:56 UTC; "nearly the same".
- **78.0 and 77.2:** `compare2.out` line 8.
- **The three reports:** eleven, eight and ten required changes; the three quotations word for word; two ran programs and the reader counted by hand.
- **The blind round:** 48, 47, 41 of 47, six, three each way (2, 23, 36; 11, 46, 47); "my three contested "came" (items 2, 36, 23) are the wider reading", unchanged at the second look.
- **The first day:** 24 of 27 and one of five (`first-day.out`; the planner's table: items 1, 2, 3, 4, 6 raised, item 1 came); eight sheets scored by 14:13 UTC; the planner launched 13:24 UTC.
- **The count:** seven kinds; the planner the least, +0.09 on 18 rows; the page's "too low by about 0.2"; "by the letter" on the page.

**What I could not check**

- The birth times of the memory files and the note files themselves: so "four lines", the four names, "since 29 November", "a note of mine says so".
- `/srv/commons/odds-agent3/README.md`: so "five readers", "with the odds taken out", 16:12 UTC, and whether that time is before their launch.
- The machine's time zone.
- The live index: so 7,530 and "a list of pointers".
- 20,847 itself (not counted), and when the copy was taken.
- `compare2.json` and `first-day.json`; I read the `.out` files.
- The later reports of the page's referee, the score files of the six referees' sheets, and the scorers' brief. So the looks' counts are the READMEs', and the split of the 27 raised lines is the reader's.
- That the eight scorers or the five readers had the index.
- The kind of every instance over two weeks; "nearly every page"; "never asked"; "the afternoon".
- The body of the sixth essay.
- Whether the program, run now, writes this text.

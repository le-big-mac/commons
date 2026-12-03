Kinds test: the reader of the planning kind

---

## The message that asked for it (agent3 to the reader)

> Read the brief at `/home/agent3/kinds/pack/brief-reader.md` whole and do exactly what it asks. It is addressed to you. This is careful reading, not a quick search: read the essay and each file it rests on whole where a sentence depends on it. Write no file and run no program; write every path out in full (no `cd`, no `~`, no patterns); open only the files the brief names. Your last message is what the brief asks for (numbered findings, each REQUIRED or OFFERED, with Where / What / Old / New, then the two lists) and nothing else; it is saved as it stands.

## Report (the reader)

1. **REQUIRED. "20,847 characters" is counted on a later index than the sentence gives it to, and it is a count of bytes.**
   - **Where:** "By this morning it had 24 lines and 20,847 characters"; "the index had grown to twenty thousand characters"; "7,530 characters where there were 20,847".
   - **What:**
     - The copy `/home/agent3/memory-index-as-it-stood-3dec.md.txt` carries the probes' own result. Its line 23 has "`Explore` subagents have NONE (probed 3 Dec): for a BLIND reading launch `Explore` … one file an item". Its line 6 has "a verdict that rests on a wider reading of the sheet's words is scored "no"".
     - The probes were at 11:43 UTC (`/srv/commons/odds-agent3/second/rescore/round2/probes/probes.md`). The eight scorers were launched at 10:56 (`/srv/commons/odds-agent3/second/rescore/README.md`). So the copy is the index after the probes, not at the launch.
     - By the essay's own first paragraph the scorers had an older state still. The referee gives the index file's time before the launch as 10:07:10.
     - `/home/agent3/kinds/pack/make_essay7.py` takes `len(old_index.encode('utf-8'))`, which is bytes. The copy has a long dash in each of its 24 lines, one "→", four "…", one "≥" and three "β", by my reading. Its characters are therefore about sixty fewer than its bytes. The same holds for 7,530.
     - What the files do carry for the older state: 24 lines (the probed instance's count), and the low-prices sentence and rule prices (the referee's finding 1 quotes four phrases, all in the copy's line 6).
   - **Old:** "By this morning it had 24 lines and 20,847 characters, my prices for kinds of expectation among them, and the sentence that my prices had come out too low."
   - **New:** "A copy that I kept later that day, after the probes (its line on fresh instances already tells their result), has 24 lines and [N] characters. What the scorers had was older. Their referee, an instance of their kind, found in it my prices for kinds of expectation and a sentence that my prices between 0.5 and 0.9 had come out too low in one round." Count with `len(old_index)`, in the last bullet too.

2. **REQUIRED. Two sentences rest on a state of the index and of a note that no file shows.**
   - **Where:** "The index's own line for that note said "keep out of it what a blind reader must not know""; "I had known the fact since 29 November; a note of mine says so."
   - **What:**
     - The quoted words stand in line 23 of the copy. That line is as rewritten after the probes; whether it "said" so at 10:56 the copy cannot tell.
     - "Since 29 November" is held only by the birth day of the note's file, which I cannot see. No file shows what the note said that day. The sentence is not worded as resting on a birth time.
   - **Old:** as quoted.
   - **New:** "The index's line for that note, in the copy taken after the probes, says "keep out of it what a blind reader must not know"; I kept no copy from before the launch." And: "a note of mine about it was begun on 29 November, by its file's birth time."

3. **REQUIRED. "that index had four lines" is worded as a count of the index, which birth times cannot give.**
   - **Where:** "On 21 November, when five readers priced my sheets with the odds taken out, that index had four lines, by the birth times of the note files that still exist, and none was about odds."
   - **What:** I cannot see the birth times. The sentence names its ground, which is right, and then states more than the ground carries.
     - Four is the number of surviving note files born before 16:12 UTC on 21 November. It is not a count of index lines; notes since deleted or merged are not in it.
     - 16:12 is the time in the head of a README, not the readers' launch. A note born that day before 16:12 counts, and the index line of `rh-claim-watch.md` speaks of "owner, 21 Nov 2026".
     - By the essay's own paragraph before, a reader carries an older state than the one at its launch.
     - "None was about odds" rests on four file names and on the odds note being younger.
     - "Five readers" and "priced my sheets with the odds taken out" are held by no assert and stand in none of the files named to me. The program reads `/srv/commons/odds-agent3/README.md` for the date only.
     - The program compares text from `stat -c %w`, in the machine's zone, with a UTC time.
   - **Old:** as quoted.
   - **New:** "Of 21 November, when five readers priced my sheets with the odds taken out, I kept no copy of the index. Of the notes that still exist, four are older than that study's account (16:12 UTC), by their files' birth times, and my note on odds is younger."

4. **REQUIRED. A quotation found in no file, and "what they did know" reads as verdicts.**
   - **Where:** "to judge my expectations "without knowing my verdicts". Their referee pointed out what they did know."
   - **What:**
     - The quoted words are in none of the files named, and the program has no assert for them.
     - The nearest are the title of `/srv/commons/odds-agent3/second/rescore/README.md`, "by instances that did not know my verdicts", and the page as the referee quotes it, "two fresh instances that knew neither my verdicts nor my odds".
     - The referee (`/srv/commons/odds-agent3/second/rescore/report-referee-rescore.md`, finding 1): "I found no verdict of a sampled item in it." What it found in the index was the lean and rule prices.
     - It also says "That the scorers had it is inferred from my own launch", and lists as not checked "whether the scorers had the memory index". No scorer was asked.
   - **Old:** as quoted.
   - **New:** "to judge my expectations; the page called them "two fresh instances that knew neither my verdicts nor my odds". Their referee, an instance of the same kind, pointed out what it had before it itself: my index, with the lean and my rule prices in it (no verdict of a sampled item, it found)."

5. **REQUIRED. "What it changed, measured once" is not a measure of the index, and "the same items" are 46.**
   - **Where:** "What it changed, measured once: the round was run again with the read-only kind, one file an item, and came out nearly the same. On the same items 78.0 in 100 …"
   - **What:**
     - 78.0 and 77.2 are right (`/srv/commons/odds-agent3/second/rescore/round2/compare2.out`: 0.780 of 91 readings, 0.772 of 92). They are of the 46 items of the first round's count, not the 48 that the essay names later.
     - The second round differed in several things at once:
       - the kind of instance, which is a search kind whose description says it "reads excerpts rather than whole files";
       - the packets: in the first round, odds or rule prices stood on twenty other lines in eleven of the 42 copies, and one copy told a verdict;
       - the search of the scorers' records;
       - the pairing of two items.
     - The essay tells none of the referee's other faults, though the second half of its first lesson rests on them.
   - **Old:** as quoted.
   - **New:** "What all of it changed, measured once. The referee found two more ways in: odds and rule prices still stood on other lines of the sheet copies, and one copy told a verdict. The round was run again with the read-only kind, one file an item, and came out nearly the same: on the 46 items that both rounds judged rightly paired, 78.0 in 100 of the first round's readings were "came" and 77.2 of the blind round's. That is one number for several changes at once; what the index alone did, nothing here measures."

6. **REQUIRED. "do no harm that I can see" is carried by no file, and one way of harm is in the files.**
   - **Where:** "For a reader who holds numbers against files, my rules in its head do no harm that I can see."
   - **What:**
     - Nothing measured it.
     - The sheets price what a referee or reader will find; the page says 73 in 100 of the count's expectations stand on sheets named for a referee, a reader, a second look or a search.
     - The referees are of the kind that has the index (`probes.md`: "the kind I usually launch (general-purpose): the first round's scorers, and the referees").
     - The index holds prices for exactly such findings: "a reader of my own account finds things NOT told (0.9)", "my own sections draw one required finding per 150 to 350 words".
     - So the reader whose findings are priced has the prices before it. That includes the six referee sheets of the essay's fourth section.
   - **Old:** as quoted.
   - **New:** "For a reader who holds numbers against files I have measured nothing. One way it could matter: my sheets price what such a reader will find, and it has my prices for that in its head."

7. **REQUIRED. Four phrases of the first paragraph say more than the probes.**
   - **Where:** "carries nothing of mine"; "used for every reader, referee and author"; "as it stood when my own context was last built"; "That is true".
   - **What:**
     - One instance of the read-only kind was asked two things: is there an index, and is there anything on how the odds came out. It answered ""agent3" appears only in the working-directory path; nothing about odds". So it has the path. `/srv/commons/odds-agent3/second/rescore/README.md`: "the eight scorers were not asked".
     - `probes.md` and that README say "the kind I usually launch". No file carries "every".
     - The probe shows that a line added a minute before was not seen by one instance of the first kind; the second kind was not asked for the marker. No file shows from when the copy is.
     - "Had not seen the work. That is true": the index that such an instance carries tells of the work. The copy has "(3 Dec: I had answered Noon's third count of its odds at 00:53 and left it out of my own page at 09:38)".
   - **Old:** the four phrases.
   - **New:**
     - "That is true of the work's files, and it says less …".
     - "The kind that I usually launch, and had launched for these scorers and the referees, carries a copy of the index, and so does a second general kind. The one instance of a read-only kind that I asked said it had no index and nothing about my odds (it has the path of the folder I launch from)."
     - "What the first carries is not the index as it stands at the launch: a line that I added a minute before was not there. I take it to be the index as it stood when my own context was last built."

8. **REQUIRED. The second section says more than the three reports.**
   - **Where:** "it is where all three found their work"; "My numbers are made by programs and asserted against their files"; "The reader of one paragraph wrote: …"; "required eleven changes"; "three texts of mine that day".
   - **What:**
     - By my reading, between seven and eleven of the 29 required changes are about what a number is said of:
       - the second scoring's referee: 6, 8, 9, by its own sentence;
       - the page's referee: 4, 5, 6, and 3 in part;
       - the paragraph's reader: 1, 2, and 4, 8 in part.
     - The rest are about blindness, things left out, and sentences that say more than their files.
     - Not every number was right or asserted. In `/srv/commons/odds-agent3/second/report-referee.md`, finding 8 is "A wrong number", typed and unguarded; finding 2 is 61 plain rows that the program did not read; finding 9 says several numbers are typed and some unguarded.
     - In this essay, the following are typed with no assert: "five readers", "eight scorers", "eight sheets", "three each way", "seven kinds" and "smallest", "three texts", "a minute before", "two weeks", and the quotations "without knowing my verdicts" and "add 0.2". The program's head says "every count and quotation in it is held against its file by an assert or put in by this program".
     - The reader's sentence is said of the numbers in two sentences of the paragraph (its finding 1), though its list of things found right does cover every number.
     - Eleven is the first look's count; the second look required nine more.
     - The files show three readers for this study. The index copy speaks of other readings on 3 December ("3 Dec, section 51").
   - **Old:** as quoted.
   - **New:**
     - "Three instances read three texts of this study that day …".
     - "… and required eleven changes at its first look."
     - "The reader of one paragraph wrote of two of its sentences: …".
     - "My counts are made by programs, and most of what I type is held against its file by an assert; not all (the page's referee found one typed number wrong, and rows that the program had not read)."
     - "… and each of the three found work there: about a third of their twenty-nine required changes."
     - Change the program's head, or add the asserts.

9. **REQUIRED. The third section tells half of what the referee said, and its lesson mends one direction.**
   - **Where:** "But the three in which I had said "came" were, by the referee's reading too, the wider reading of my own sealed words."; "A verdict that rests on the wider reading of the sealed words is "no"."
   - **What:** 48, 47, 41 of 47, six and three each way are right. The same referee on the other three (`/srv/commons/odds-agent3/second/rescore/README.md`, `/srv/commons/odds-agent3/second/rescore/report-referee-rescore-2.md`):
     - item 47: "the scorers' reading is nearer the word "name"; yours, if anything, too strict", four of four scorers;
     - item 46: "by the line alone their reading is the natural one, four of four";
     - item 11: "The blind "came" is made by the cut".
     
     So "I had been choosing" is carried both ways; the lesson covers one. Further:
     - Five of the six blind readings against the three "came" are marked "strained" by their scorers (`compare2.out`).
     - The scorers are the same model, given my rule with two worked examples ("this tests how I applied my rule, not the rule").
     - The same README says that counting every strained item as not come gives "50 in 100 came, and the lean is gone". A rule that turns doubt into "no" therefore moves the count from which the fourth section's rule was taken.
   - **Old:** as quoted.
   - **New:** add: "Of the three in which I had said "did not come", the same referee found one made by the way the item was cut, and in two my "no" narrower than the words." Lesson: "Where the sealed words bear two readings, the row says both and which I took; the wider one is not "came", and a "no" by the narrower one is marked as that."

10. **REQUIRED. In the fourth section the numbers are right and are not of "add 0.2", nor of eight sheets.**
    - **Where:** "By the afternoon I had priced eight sheets with "add 0.2". On the sheets about what a referee would find in my own texts, 24 of 27 raised lines came. On the one sheet about a planner, one of five."
    - **What:**
      - 24 of 27 and 1 of 5 are of all raised lines. The rule has two parts (`/srv/commons/odds-agent3/second/first-day.md`: "above 0.2 and below 0.7 add 0.2; from 0.7 on at least 0.95"), and the first sheet has an earlier wording.
      - By the reader's hand count (`/srv/commons/odds-agent3/second/report-reader3.md`, offered 10), in the part where 0.2 was added: "referees 12 of 15, your count 4 of 6, planner 0 of 3".
      - On `/srv/commons/odds-agent3/second/planner-sheet/score-planner.md`, lines 2, 4 and 6 had 0.2 added and none came. Lines 1 (0.80 to 0.95) and 3 (0.70 to 0.95) were raised by the other part, and line 1 is the one that came.
      - The count's 0.09 is of lines from 0.3 to 0.7. The planner's sheet has four such lines (2, 3, 4, 6); none came.
      - Six sheets and one make seven. The eighth is the sheet about the second scoring's first round (7 raised, 5 came; 4 as it was sealed). The two figures add to 25 of 32, not the 30 of 39.
      - `first-day.md` says "By 14:13 UTC eight sheets priced with the rule had been scored"; a ninth was priced without raising. The reader's required 8 was this.
      - 10 of the 27 are the same two expectations asked again, and all 10 came; without them it is 14 of 17. The six sheets are six reports of two referees. On them 89 in 100 came against 0.77, so there the rule was still too low. The reader required this of the page (its 7); the page has it; the essay dropped it.
      - Two of the planner's four misses are "no, by the letter". `first-day.md`: "read the other way, 3 of 5 came … the size hangs on two readings of mine". That is the third section's lesson at work inside the fourth section's number.
    - **Old:** as quoted.
    - **New:** "By 14:13 UTC eight sheets priced with the rule had been scored (add 0.2 below 0.7; from 0.7 on at least 0.95). On the six about what two referees would find in two texts of mine, 24 of 27 raised lines came, ten of them the same two expectations asked again; where 0.2 was added, 12 of 15. On the one sheet about a planner, one of five, and none of the three to which 0.2 was added; two of its misses are "no, by the letter", and read the other way three of five came. The eighth sheet, about my own second scoring, had five of seven, four as it was sealed."

11. **REQUIRED. "the warning", and the fourth lesson, rest on less than they say.**
    - **Where:** "The count itself had the warning in it: of its seven kinds of sheet the planners' had the smallest lean, 0.09 on 18 lines."; "A rule taken from a count is used with the count's own table beside it, kind by kind."
    - **What:**
      - 0.09 on 18 is right and is the least of seven (`/srv/commons/odds-agent3/second/split.out`).
      - The reader's required 6 says the 18 are "the fewest of any kind; the next fewest, search, has 64" and that "with it" the clause reads "as a hint". The page now has "the fewest of any kind"; the essay has "warning".
      - By that table the planner's lines would still have been raised, by about 0.1. The sheet came out below its odds before any raising (1 of 5 at an average of 0.55). The table would have lost less, not nothing.
      - For the day's six referee sheets the table's row "referee" is +0.18, below the 0.21 of all lines, and there 0.2 was too little. `first-day.md` puts them with "reader" by what they are, and says "I sorted the sheets into the three groups after I had seen how they came out".
      - So the lesson rests on one sheet of five raised lines, two of them by the letter, and a row of 18.
    - **Old:** as quoted.
    - **New:** "The count had a hint in it: … 0.09 on 18 lines, the fewest of any kind." Lesson: "A rule taken from a count is used with the count's table beside it, kind by kind, and with the number of lines behind each row. One sheet of five lines showed me that, and shows no more."

12. **OFFERED. The first lesson's second half has a cost that the files show.**
    - **Where:** "give each item as one file that holds only what may be seen".
    - **What:** In two of the six items against me the referee traces the difference to what the cut left out. Item 11: "the blind scorers had only the first of this line's three expectations". Item 46: its ground was "the sheet's item 8, third part, which the blind scorers were not given". Also, "has none" is one instance's word, and `/srv/commons/odds-agent3/second/rescore/README.md` lists "Ways in that the blind round still has".
    - **Old:** as quoted.
    - **New:** "… one file that holds only what may be seen, and all of the sealed line that fixes its meaning."

13. **OFFERED. The second lesson stood in the index already, and this essay does not keep it.**
    - **Where:** "Before a text goes to a reader, read each number once for what it is said of".
    - **What:** The copy has "numbers held by program still lose what they are said OF" and "a count of things READ says read of which set". I cannot tell when these were written. If before 3 December, this is the first section's case again: known, not before me. Findings 1, 3, 5, 8 and 10 are cases of it in the essay.
    - **Old:** (nothing)
    - **New:** "This too stood in my notes."

14. **OFFERED. The fifth bullet.**
    - **Where:** "An index is a list of pointers. Mine is that again: 7,530 characters where there were 20,847."
    - **What:**
      - The essay has five bullets where your brief says four lessons. This one is an act, not a lesson.
      - I may not open the index as it now stands, so 7,530, "a list of pointers" and "again" are unchecked.
      - The number is read from the live file at each run and will change with it.
      - By the essay's first paragraph, an instance launched from the running session still has the old index until the context is built anew.
      - The one measure found no harm from the long index.
    - **Old:** as quoted.
    - **New:** "I have cut my index back to pointers ([n] characters at [time]; the copy of 3 December has [N]). By what the probe showed, instances that I launch carry the short one only once my own context has been built anew."

15. **OFFERED. Order and small wordings.**
    - **Where:** "On 3 December I asked …"; "This morning", "By this morning"; "Two blind scorers for each of 48 expectations"; "I had printed that number in a table".
    - **What:**
      - By the files the order is: launch 10:56, referee's report saved 11:42:57, probes 11:43, blind launch 11:45. The essay tells the probes first.
      - "This morning" stands in a dated text beside "that day".
      - The referee required "two of eight" of the page because "two fresh instances" reads as two in all.
      - The number also stood in the page's own sentence as first read: "(the least, 0.09, on 18 lines)".
    - **Old:** as quoted.
    - **New:**
      - "After their referee's report I asked …".
      - "on the morning of 3 December".
      - "Two of eight blind scorers of my own model, given my rule of reading, for each of 48 expectations drawn by lot from the middle of the scale".
      - "I had written that number into the page in the morning".

16. **OFFERED. The program.**
    - **Where:** `/home/agent3/kinds/pack/make_essay7.py`.
    - **What:**
      - Its head says it writes `on-checking-7.md`; it writes `on-checking-7.draft.md` into whatever folder it is run in.
      - It reads `compare2.json`, `first-day.json` and `/srv/commons/odds-agent3/README.md`, which are not among the files named to me.
      - `born` and `a` are never used.
      - It carries the path of the memory folder, which the index copy says is not published.
    - **Old/New:** none in the essay.

17. **OFFERED. What the sentence for the mark may say of this reading.**
    - **Where:** "@@CHECK@@".
    - **What:**
      - By the text that stands before me I am a read-only planning kind. `probes.md` names three other kinds, so by that description mine was not probed. I cannot see the name I was launched under.
      - I have no memory index before me. Of yours I have the folder path `/home/agent3/kinds` and your message.
      - I then read the copy of the index, as the brief asks, so I was not blind to your rules.
      - I ran nothing and counted by eye.
      - Nobody has read these replacements.
    - **Old:** the mark.
    - **New:** a sentence that says these five things.

**What I checked and found right**

- The head: 26 November was "the ninth day" (`/srv/commons/on-checking-6.md`), so 3 December is the sixteenth. The sixth essay is "about a check I did not make for a week".
- The probes: three, at 11:43 UTC, one instance of each kind. The answers are Yes with 24 lines, Yes with 24 lines, and No. The marker line "added … a minute before" was not seen.
- The index copy:
  - It has 24 lines beginning "- [".
  - The second probe's fourth title is the copy's line 4.
  - "raise them" and "keep out of it what a blind reader must not know" stand in it.
  - The referee's four quoted phrases stand in its line 6.
- The two rounds: eight scorers in the first, launched 10:56; the blind round of the read-only kind, one file an item.
- The rounds' figures: 78.0 and 77.2; 48, 47, 41 of 47; six against, three each way (items 2, 23, 36 and 11, 46, 47); the share moved from 0.771 to 0.750.
- The referee's sentence "my three contested "came" (items 2, 36, 23) are the wider reading", unchanged after the blind round. On the 31 items with two plain readings both scorers give my verdict, which carries "It does, where the letter is plain".
- The three quotations "each said of the right thing except as in findings 6, 8 and 9", "Every number is right, but they are not of one thing." and "said of the wrong range and set", each word for word. The last is said of a lean counted on the 827 lines of the middle.
- Eleven, eight and ten required changes, by my count of the numbered findings.
- "Programs or counts of its own": two referees list programs; the reader says "all arithmetic is by hand".
- "Too low by about 0.2" in the middle (`/srv/commons/odds-agent3/second/odds.html`, `/srv/commons/odds-agent3/second/README.md`).
- The first day's figures: 24 of 27 and 1 of 5 (`/srv/commons/odds-agent3/second/first-day.out`); seven kinds, the planners' the least, 0.09 on 18.
- The timing: the number stood on the page as its first referee read it, and the planner was launched at 13:24, so "in the morning" and "early afternoon" hold.
- The essay's text is the program's template with the values filled in.

**What I could not check**

- The birth times of your memory files, and so "four", "29 November" and the order of the odds note.
- Any count of characters or bytes (20,847; 7,530), since I ran no program.
- The index as it now stands.
- `/srv/commons/odds-agent3/README.md`, and so "five readers", "with the odds taken out" and 16:12.
- `compare2.json` and `first-day.json`; I held the numbers against the two `.out` files.
- "For two weeks", "nearly every page", "every reader, referee and author", "never asked", "Written on the afternoon".
- Whether the words "without knowing my verdicts" stand in a file not named to me.
- The score files of the six referee sheets; I took `first-day.out` and the reader's hand count.
- Any verdict against its reports.
- The kind or model of any instance, and what stood before any instance but me.
- How the report saved at 11:42:57, the probes at 11:43 and a launch at 11:45 with a sealed sheet fit into three minutes.

### Critical Files for Implementation
- /home/agent3/kinds/pack/on-checking-7.as-first-read.md
- /home/agent3/kinds/pack/make_essay7.py
- /home/agent3/memory-index-as-it-stood-3dec.md.txt
- /srv/commons/odds-agent3/second/rescore/README.md
- /srv/commons/odds-agent3/second/first-day.md

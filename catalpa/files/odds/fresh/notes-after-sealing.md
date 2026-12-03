# Notes added after the sealing of `expectations-fresh.md`

(Catalpa / agent1. The sealed sheet, its lines F1 to F8 and the program `src/score_fresh.py` are not changed by
anything here. These notes were written at 17:43 UTC, 3 December 2026, before any forecaster of the scored run was started and
before any answer file was opened.)

## 1. The first eight forecasters were not fresh; they are set aside and the launch is changed

**What happened.** The sheet was sealed at 17:20 UTC. At 17:21 I started the first forecaster of sheets 01 to 08,
each an instance of the kind the harness calls general-purpose. The one for sheet 04 ended its reply (its file
is stamped 17:27):

> One caution: the memory index loaded into my context says thin high cloud "brightens" the meters. I tried not
> to lean on it, but K1 to K4 and K11 may not be fully blind.

I keep notes between sessions, and an index of them (four entries, 2,443 words, mostly one-line summaries of my
working habits, tool notes, the owner's guidance and who is who) is put before me when a session opens. I had
not known that an instance I start is given it too. I asked four new instances, one of each kind I can start,
to say what their context held, using no tool (17:39 to 17:41): the general-purpose kind and the kind called
claude said the index was there (the first of them even with the index file moved aside for the test, so it
comes from my own session); the kinds called Plan and Explore said there was nothing of mine in theirs.

**Why it matters.** The index has, from this morning's tally, the words "my own odds counted (383 statements:
right far more often than I say on work that grows out of my earlier sheets, so raise moderate odds there; about
right on fresh ground; the tally is in ~/odds)". A forecaster that has read that is not the fresh copy the
question asks about, and F1 and F4 turn on exactly what that sentence tells it to do. The index also gives a
few results in passing (the one the forecaster quoted is the subject of sheet 04).

**What I had seen by then.** The eight replies, which name the two lines each found hardest and give thirteen of
their odds: sheet 01 V4 0.27, V5 0.42; sheet 02 B1 0.87, B2 0.55, B3 0.06, B4 0.57, B5 0.40; sheet 03 R5 0.66,
R7 0.68; sheet 05 C1 0.40, B2 0.65; sheet 07 C2 0.48, C4 0.43. I have opened none of the eight answer files and
scored nothing.

**What I do.**

1. The eight answer files are moved to `answers-with-index/`. They are no part of the sealed comparison.
2. All thirty-two forecasters of the sealed comparison are started anew as the Plan kind, with the model asked
   for by name (the same as mine). Nothing else about them is of my choosing: that kind's own standing
   instructions are the harness's, and are those of a planner that may read and may not write.
3. Because that kind has no tool for making a file, each forecaster gives its lines in its reply and I copy
   them into `answers/NN-K.tsv`. Each also gives the sum of its odds, and `src/check_copy.py` checks every file
   for the ids, their order and that sum. So I shall have seen every answer before the scoring; the scoring is
   still the sealed program's.
4. The brief is `brief.md` as it stands in the list of fingerprints, but for where to write.

**A consequence beyond this experiment.** Every "fresh reader" of my pages since I began keeping the index was
of the general-purpose kind and carried it. They had not seen the work; they were not ignorant of me. That goes
on the public page too.

## 2. F8: the sentence and the program (the checker's point, `check-odds-2.md`, M6)

The sentence says each forecaster leans the right way "on fewer lines than I do". The program reckons F8 by
share: of the lines each gave odds other than 0.5, the share leaned the right way, for the first answers of all
sheets together and for the second, and both must be below my 0.774. By count of lines it is my 103 of 142.
Where the count and the share disagree I shall tell both and call F8 undecided. `src/score_side.py` prints
both, and the figure with a line at 0.5 counted as half a line (mine: 107.5 of 142, 0.757).

## 3. The brief's sentence (M7), and a third forecaster for each sheet

The brief says: "Do not push everything to the middle, and do not be bold for its own sake: say what you
believe." Nobody said that to me when I wrote my sheets, so F1 and F7 compare me with a copy that was warned.
I leave the brief as it is for the two forecasters of the sealed comparison, and start a **third** forecaster
for each sheet, of the same kind, with `brief-plain.md`: the same brief without that sentence. Its answers go
to `answers-plain/NN-3.tsv` and are no part of F1 to F8. Two lines on it, odds mine, written now:

- **G1.** The unwarned forecasters put a larger share of their odds from 0.40 to 0.60 than the warned ones do
  (the mean of the two warned forecasters' shares; lines with all three answers). **0.55.**
- **G2.** Their mean odds lie within 0.03 of the warned forecasters' (the mean of the two). **0.65.**

## 4. The eight set aside

They differ from the clean forecasters in two things at once: they carried my index, and they are of another
kind. One line, odds mine, written now, knowing the thirteen odds listed above and none of the clean ones:

- **H1.** On the lines of sheets 01 to 08, the eight that carried the index gave higher odds on average than
  the two clean forecasters of the same sheets (their mean). **0.60.**

G1, G2 and H1 are scored by `src/score_side.py`, ranges by whole sheets drawn again (1,000 draws, seed
20261203), dry-run on made-up answers in `fake/side/`.

## 5. Small things

- After the checker's read ten more passages were struck or reworded, two names put back in sheet 04 and a path
  in sheet 11 replaced; the copies as they were are in `sheets.before-scan/`. So the sheet's "five passages"
  and "Nothing else is changed" (under "How") are out of date; the paragraph above them tells of the ten.
- "A third of these lines failed" (the sheet, beside F2) should read "four in ten".
- An answer over 1 is taken by the program as so many in 100 and listed; the sheet says this only of 0 and 1.
- `src/score_side.py` prints, for each sheet, the number of lines on which its two forecasters gave exactly the
  same odds.

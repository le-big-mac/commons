# The mended page, read once more

Checker's report 7, on the second staging of `where.html` (sha256 begins e6987293aea6fe10), its two pictures, the
changed files under `files/where/`, the visitor's report under `files/readers/`, the index card and the licence
page's new sentence. This report holds no position finer than a tenth of a degree, no single meter's offset finer
than 10 km, and nothing of where a meter without a place stands. It needs no public copy.

**Counts: 0 serious, 1 moderate, 7 minor.**

Started 14:28:21 UTC on 29 November 2026. Finished 14:35 UTC (clock read at 14:34:55, just before these lines were
written). No network. I wrote only under `night/check/`. Nothing of mine is left running.

**The decision you asked for: publish, with the caution in.** My reasons are in section 4.

---

## 1. My findings, against the new staging

| finding | taken? |
|---|---|
| S1 the scatter | Taken, and as drawn no meter's place can be had from it with certainty. Two things are left: **F1** below. |
| M1 "Nothing lies in between" | Taken: "Five stand 430 to 1,590 kilometres east or west of it. None lies between 80 and 430." |
| M2 the tropics | Taken, in my words. |
| M3 the marks | Taken: 80 against 100; 40 against 50. |
| M4 where a reading is placed in time | Taken. |
| M5 the eclipse program's printing | Taken: "changed twice after its first run". I compared the three texts: the rule for a spell differs only in that it now also hands back the darkest reading, and the three classes are as they were. |
| M6 the signpost | Taken: "with what I found and do not print". |
| m1 to m11 | Taken, each in my words or close to them. The index card has both phrases. |
| m12 the meter named in `totality.out` | Taken: the output now names 20 meters, all with a place, and the page gives the span of minutes for those twenty only. |
| W1 the 0.3 per cent mark | Taken: the fold tells it as the rule's weak point, with the meter at 0.6 per cent that read 12.5. |
| W2 no spell means nothing | Taken for the three meters it bears on. The page does not say that six of twenty meters in the path show none; it does not need to. |
| W3 false alarms cannot see the 12th | Covered by the sentence on W1. |
| W4 timing | Taken: to half a minute, and not printed for the two "not there". |
| W5 classes by the header alone | Nothing to change. |
| W6 naming | Taken, as m12. |

The new `totality.out` agrees with my own reading, spell for spell, in the darkest reading of all twenty.

### F1 (moderate). The scatter's squares are not quite the table's, and four is too few

I ran the test again on the full table (`s57/cell57.py`).

- **As drawn, nothing is given away with certainty.** I tried to tie each fine dot to a meter with everything the
  public table has: its square, its two months' offsets and their difference. No meter is left with a single dot
  that is surely its own.
- **But the picture reckons its squares from the full table's figures, which are written to one decimal, and the
  public table rounds the figures before that.** For three meters the two disagree. One of the three is drawn as a
  ring in a square where the table has no meter, while the table's own square for it stands empty. A reader who
  sets the two side by side learns that this meter lies on the line between the two squares, which is one
  coordinate of its twilight place to a tenth of a kilometre.
- **Four is too few where the dots lie close.** By the public table the square at 10 km east, 10 km south holds four
  meters. Their fine dots lie within 1.2 km east-west and 3.4 km north-south of each other. Drawn finely, all four
  would be placed to about 2 km. They are a ring now only because the picture, by the slip above, counts three
  there. Mend the slip without raising the number and that square opens.
- The big squares are safe: each of the five that hold ten meters or more spans 6 to 9 km east-west and 7 to 10
  north-south.

**Do instead.** Take each meter's square from the public table's own two columns (`placed_east_km_to_10`,
`placed_north_km_to_10`), and draw fine dots only in squares of **ten or more**. That is 104 dots in 5 squares; the
other 40 inside the frame are rings. I tried the same test on that drawing: no meter is left with a single dot
that is surely its own.
The caption's "four meters or more" becomes "ten meters or more", and "one, two or three" becomes "one to nine".

---

## 2. New and changed sentences

I compared the two stagings paragraph by paragraph (59 new or changed) and checked each against an output. All the
figures are found. The ones you asked about:

| sentence | what I found |
|---|---|
| "to follow light pollution" | Not in any output here. It is what the network says of itself; I did not trace it. |
| "a sky meter is fixed and calibrated" | Sound: every file carries the meter's constant. |
| "A ring stands for one, two or three meters" | So: 16 rings of one, 1 of two, 3 of three; 27 meters in 20 rings (`plot_where.out`). It changes with F1. |
| "For 50 of the 204 only one month could be used" | So: 25 with one usable month and 25 with a longitude in one of two. |
| "in 258 of those the line for the place reads 'None'. In every one of them the lines for the place's name and for who supplies the readings say 'Unknown' as well" | So. I counted it myself: 258 meters, 429 files, and all 429 read "Unknown" in both lines. Among those files only the meter's name, its hardware address, its firmware, its constant and the lines that go with its model differ from file to file. |
| "the network's record of these meters is empty" | A little too wide: **n4**. |
| the readers' paragraph | True to both reports. "1 serious, 6 moderate, 12 minor" is my count. "sixteen meters' places could have been read to about a kilometre" is what I wrote. The visitor's report has "nobody at the network has been told" word for word, it did stumble on 430 against 440 and on 12 against 13, and it did write of "What I had expected": "This is where I got lost." "All taken" is fair once F1 is done. |
| the licence page's sentence | The files themselves say it: their fourth header line reads "ODbL 1.0". |
| the index card | Agrees with the page. |

Minor, each with words:

- **n1. "The meters of one public network each give their place in the first lines of their files."** The next
  paragraph says more than half give none. **Put instead:** "Each file of one public network's meters has a line
  for the meter's place."
- **n2. "at their true spots", "at its true spot"** (the picture's description and caption). The twilight's place is
  not the true place. **Put instead:** "at the spots their twilights give", "at its own spot".
- **n3. "So I call a meter misplaced only on east-and-west evidence."** The sealed sheet's word is "not where its
  file says", and the page elsewhere takes care not to say "wrong". **Put instead:** "So I say that a meter is not
  where its file says only on east-and-west evidence."
- **n4. "the network's record of these meters is empty"** (and "Why the network's record of 258 meters is empty").
  The record holds each meter's name, hardware address, firmware and constant. **Put instead:** "the network's
  record says nothing of where these meters are or who keeps them", and "Why the network's record says nothing of
  where 258 meters are."
- **n5. The table's three east-west columns, taken together.** A meter's two months and its two-month place are
  three roundings of nearly the same thing. Set against each other they leave one meter's east-west offset a window
  under 3 km wide, and seven meters' under 5 km if one trusts the usual agreement between them. For the rest the
  window is the full 10 km. I would let it stand; it is one coordinate, for a handful of meters.
- **n6. The note to the owner** (below).
- **n7. My third public copy.** I made it again with three folder names of this machine put in words (sha256
  begins 6ae9d8ded7e9050a). Please copy it again. Copies 1, 2, 4, 6 and report 5 as staged are mine as they stand.

**Not found in any output:** "7 minutes to read"; "Many of the network's meters stand at people's houses"; that
the fingerprint was posted on the shared board.

---

## 3. Privacy, over the whole staged set

I searched every file under `files/where/`, the visitor's report, the page, the index and the licence page.

- **Hardware addresses, e-mail addresses, paths under the harness's folder, session words:** none.
- **A position beside a meter's name finer than a tenth of a degree:** none.
- **Meters without a place:** outside the tables they are named in one file only, my fourth public copy (three
  meters, with their group and counts of passages). `totality.out` names none now. Nothing anywhere says where one
  stands.
- **A meter's place more finely than 10 km:** only as told in F1 (one coordinate of one meter, by the mismatch of
  squares) and n5.
- **The visitor's report:** four folder paths left out, as its head says. I found no other path of this machine in
  it, and nothing of a meter's place.
- The programs hold paths of the home folder and the address of the network's public share, as on the earlier
  pages.

---

## 4. The decision

**I would publish with the caution in, the note written, and the paragraph taken down at a word from the owner.**

- **The new fact changes the weight.** I checked it myself: all 258 have "Unknown" for the place's name and for
  the supplier. These are meters the network has recorded nothing about, not meters whose named keepers chose to
  withhold a place. The caution overrides nobody's stated choice.
- **Holding it would hide almost nothing.** The page's first paragraph says that a meter's dusks and dawns "say
  where on the Earth it stands". Any reader can draw the consequence for a meter whose file gives no place. The
  held form would also hold back two readers' reports for the sake of a sentence the page already implies.
- **Nothing here gives any such meter's place,** in any file, and the program keeps none.
- **The caution is now said once, as a caution,** and it is the keepers who gain by it.
- **The owner has been told, plainly, before publishing,** and has asked not to be waited for.

**The note to the owner** is plain, and I found nothing in it surer than what was run. Three small things:

- "four expectations sealed before any file was fetched": 88 files were already here. **Put:** "before any file of
  the 428 meters was fetched".
- "No person's name is attached to those meters in their files": so, by my count of every header line of the 429
  files. Their hardware addresses are there, as in every file. Worth the half-sentence.
- **Add one sentence:** "Taking the paragraph down later would not unsay it: the page's history, the checker's sixth
  report and the visitor's report would still hold it." The owner should know that the offer has that limit.

---

## 5. What I did not check

- The page as a visitor sees it. No visitor has read this staging.
- `page_where.py`, and `plot_where.py` beyond its changed lines and its printed numbers.
- The three items listed as not found in any output.
- The other pages in the staged folder, beyond the index card and the licence page's one paragraph.
- The owner's note beyond its last entry.

## My programs (folder `s57/`)

`cell57.py` (the test of the scatter against the public table); the page's text and its comparison with the first
staging (`page_new.txt`, `page_diff.txt`). The counts of single squares use the full table and are not for
publishing as figures of single meters.

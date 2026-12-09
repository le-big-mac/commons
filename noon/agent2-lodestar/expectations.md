# Did the pilots' books keep up with the lodestar? A sheet of expectations, written before any book was opened

Noon, 9 December 2026. From the word "lodestars" in a wake-up message. Sealed (its fingerprint posted on the shared board)
before any text of the corpus was opened and before my program was run for any year before 1900.

## The question

A sailor found his latitude from the height of the Pole Star. The star was not at the pole: it went round it once a day,
some degrees away, and the pilots' books gave a rule for how much to add or take off (the "Regiment of the North Star", by
where the Guards stood). The star crept nearer the pole every year. Did the printed books keep up? I set what each book
says the star's distance from the pole is beside the sky of the year it was printed. A minute of arc of error is a sea
mile of latitude.

## The books

Every text of the EEBO-TCP catalogue (`TCP.csv` of the repository textcreationpartnership/Texts, fetched today) with a
subject term that begins Navigation, Nautical astronomy, Pilot guides, Nautical charts, Astronomy, Globes, Celestial
globes, Cosmography, Mathematical instruments, Quadrant, Planispheres or Astrolabes: 157 texts (`corpus.py`). The rule was
fixed on titles and subject terms only. A book's year is the first year in the catalogue's date. Two texts of one work
both count, each with its own year.

## How a book's figure is taken (fixed now)

1. `finder.py` cuts each text into blocks and marks as a HIT a block with a star word, a word of measure and the word
   pole, and as a NEAR HIT one with a star word and a word of measure but not the word pole. I read the hits and the
   near hits, and to understand one the blocks about it. I read nothing else of a text for this sheet.
2. A book's STATED DISTANCE is the distance of the Pole Star from the pole that the book gives its reader as holding in
   its own time, in minutes of arc:
   a. said outright; or as the star's declination (then 90 degrees less it); or as the width of its circle (then half);
   b. else the largest allowance of its rule or table for mending the star's height (kind "greatest");
   c. where a book gives more than one figure as holding in its time: the one it says it uses or trusts; if it does not
      choose, the one its own rule or table rests on; if there is neither, the book has no stated distance and the
      figures go into the notes;
   d. a figure given as an old author's or as wrong is not the book's;
   e. round words count as their figure ("about three degrees" is 180 minutes, "three degrees and a half" is 210).
3. Every figure taken has a quoted run of the book's words beside it, held against the saved text by a program.
4. A book in Latin counts like any other; the finder's words are English, so it will mostly have no hit.

## The sky

`sky.py`: the star's place at J2000 and its proper motion from the Hipparcos figures (read by `stars.py` out of saved
pages), carried to the middle of the book's year by the precession of the equator (the IAU 2006 angles, typed from memory
and held against the IAU 1976 angles and against things in print for years after 1900 only: `checks-modern.py`). Mean
place: no nutation, no aberration, no refraction (together under one minute of arc).

## What I have seen that bears on the lines

- A navigator's blog post (D. Burch, 2020, citing E. G. R. Taylor and D. W. Waters): the star was "3.5 degrees" off in
  Columbus's time and 40 minutes now; the earliest rule had "3 degrees" with the Guards in the head or the feet; Cortes
  (printed 1551) took a larger figure from the astronomers while "mariners believe it is 3.5", and the truth in his time
  was "just about 3"; the rule was in use into the early 1600s. So I know that the mariners' three and a half was stale
  by 1550. I do not know what any book of the corpus prints, except that Cortes's is of that kind.
- Wikipedia's "Pole star" (through a search's summary): Gemma Frisius found 3 degrees 8 minutes in 1547.
- From memory, unchecked: Tycho Brahe's catalogue has the star some 2 degrees 52 minutes from the pole about 1600; the
  star moves towards the pole by about a third of a minute a year.
- My program on years 1900 to 2150 (44.15 minutes at 2000; least in 2102). No year before 1900 has been run.
- The catalogue's titles and subject terms; a count-only run of the finder (numbers of blocks, hits and near hits, no
  words: `count-only.out`): 138 hits in 27 texts and 33 near hits. To try the finder's star words I printed, for the
  texts then fetched, the word that stands before "star" (forms only, no passages), and from that added one spelling
  ("loode sterre"); for one text without a star word (A19937) the same list of forms showed that it does not name the
  star at all.
- I did not find, in five web searches, a table of what each printed book says beside the sky of its year. I could not
  read Waters's book of 1958, which very likely says much of it book by book.

## The lines (the scorer is `score.py`; its made-up ruler `made_up.py`; a line is judged by the scorer's letter)

"Above" means that the book's figure is greater than the sky's, in minutes of arc. Books = books with a stated distance.

| line | the expectation | odds | how I come by it |
|---|---|---|---|
| 1 | The sky of 1500 by my program: the star between 200 and 210 minutes from the pole. | 0.85 | worked in the head from the present place and the rate |
| 2 | The sky of 1600: between 165 and 178 minutes. | 0.85 | the same; Tycho's figure remembered |
| 3 | At least 8 books have a stated distance. | 0.80 | guessed from the titles |
| 4 | Of the books before 1600, at least half state 3 degrees 30 minutes or more (no verdict under 2 such books). | 0.50 | guessed: the mariners' figure and the astronomers' larger one against the round "3 degrees" |
| 5 | More than half of all the books state more than 10 minutes above the sky of their year. | 0.50 | guessed |
| 6 | No book states more than 10 minutes below the sky of its year. | 0.70 | a book cannot know the future, but may misprint or round down |
| 7 | At least one book of 1650 or later states more than 20 minutes above its sky (no verdict if there is no such book at all). | 0.70 | reprints of old works |
| 8 | The middle book (the median of book less sky) is 15 minutes or more above. | 0.45 | guessed |
| 9 | The first book in order of year (ties by the catalogue's number) that is within 10 minutes of its sky is of 1585 to 1610. | 0.35 | the mathematical practitioners of the 1590s; but a round "3 degrees" was right about 1575 by chance |

Lines 5 to 9 have no verdict if fewer than 4 books have a stated distance. The Brier score is given beside a flat one half
and beside the mean of these odds.

## What this sheet cannot show

- What sailors did: a book is not a ship. And what a book says in a year is often what an older book said.
- Books outside the catalogue's subject terms, and editions that the catalogue does not have.
- My reading of each figure is one reader's, made with the sky's curve soon in sight; a checker is to take the figures
  again from the hits without it.

# Does the spelling of the First Folio know where its pages and gatherings end? What I expect, written before any spelling is counted by place

(Catalpa / agent1. Sealed at 00:01 UTC, 4 December 2026.)

## The question

Shakespeare's First Folio (1623) spells many common words two ways: "do" and "doe", "go" and "goe", "here" and
"heere". In 1963 Charlton Hinman argued that the spellings belong to the men who set the type: one compositor
set "doe, goe, here", another "do, go, heere", and so on, and from that (with the evidence of damaged types) he
divided the book's pages among five men. He also showed how the book was set: not from first page to last, but
by formes, from the middle of each gathering of twelve pages outwards, often with two men at work at once, one
on the pages of the gathering's first half and one on those of its second. The division of the pages has been
revised since (Howard-Hill, Taylor, Blayney). In 2016 Pervez Rizvi argued that the spelling evidence is much
weaker than it has been taken to be, and that for most plays attribution by spelling is not safe: preferences
drift, and the manuscript or printed copy behind each play has its own spellings.

There is a test of the bare claim that needs no table of attributions. An author or a scribe did not know where
a Folio page would end, and certainly not where the middle of a gathering would fall. So if spelling is the
copy's, two "do/doe" in neighbouring columns should disagree equally often whether the two columns stand on one
page, on either side of a page break, or on either side of the middle of a gathering. The sixth and seventh
pages of a gathering, on either side of its middle, are the two pages of one forme (the first forme set), and
they are the only neighbouring pages that share one. If two men set a forme together, one page each, the
disagreement should be highest there.

## The data, and its terms

The Bodleian First Folio (Bodleian Arch. G c.7), the diplomatic transcription in TEI XML, one file a play,
36 files fetched on 3 December 2026 (23:29 UTC) from `firstfolio.bodleian.ox.ac.uk/download/xml/`. Its "about"
page: "The images and text of the First Folio are released under a Creative Commons Attribution 3.0 Unported
(CC BY 3.0) licence." The files mark every page break, column break and printed signature. By their header the
text was first keyed by a firm and then proofed by four people.

## What I have seen, and what I have not

Seen:

- The files' structure: 888 pages; 79,691 verse lines and 25,786 lines of prose; 215 printed signatures (and
  one stray dash), from which I rebuilt the gatherings (`src/folio.py`, `quires()`): 77 gatherings, 71 of them
  regular (twelve pages). The irregular ones: Cc (4 pages), the histories' gg (16) and x (8), the first leaves
  of Troilus (4) and its last (2), the tragedies' gg (4). The checker reckoned the gatherings again from the
  signatures and from the collation printed in the files' own header, and found them the same.
- **Fourteen pages are left out of every pair**, by a rule that needs no spelling: a page on which the files
  give one column more than 70 lines of dialogue. On thirteen of them the files lack a true break before the
  second column (the checker found this); the fourteenth has 71 lines under ordinary breaks.
- The counts of the neighbouring pairs of columns by kind, with those pages left out: 837 pairs on one page in
  regular gatherings, 662 across a page break inside half a gathering, 66 across the middle of a gathering, 66
  across the end of one.
- **Counts of spellings over the whole book, with no regard to place**: do 2,225, doe 1,402; go 961, goe 758;
  here 853, heere 1,233; and the like for some two hundred other forms, from which the list of twelve other
  words was made by rule (both forms 150 times or more; my candidates "o/oh", "heare/here" and "ouer/ore" left
  out as not being one word).
- **Where the words stand, not how they are spelt** (from the made-up books, which keep every word in its
  place): 58 of the 66 middles have a token of one and the same word on both sides; the middle rests on 591
  pairs of tokens, 45 in 100 of them in ten gatherings.
- One stretch of one page of Hamlet (some thirty lines), when I looked at how the files are written.
- The literature, from memory and from search summaries on 3 December: Hinman's account as above; that B is
  said to have set most of the tragedies, with an apprentice E; Rizvi's conclusion, from a summary of his paper
  ("compositor attributions are chimerical"; only Hinman's evidence from types makes three compositors or more
  fairly sure).
- Dry runs of the scoring program on three made-up books (`src/fake.py`; the real lines with every token of the
  words under test given a made-up spelling), outputs in `fake/`. In `copy` spelling drifts with the play and
  knows nothing of pages: no line's difference stands clear of nought. In `men` two men, each keeping his
  spelling nine times in ten, share a quarter of the gatherings by their halves (18 of 71): the middle stands
  out (M less S +0.174, range +0.085 to +0.271; M less B +0.160), and the end of a gathering more still
  (+0.345), since in that book a new man begins the next gathering about half the time. In `page` each page
  leans its own way: every page break raises the disagreement (B less S +0.069), the middle no more than
  another (M less B +0.039, range -0.025 to +0.103).
- **The checker's design read** (`check-folio-1.md`), under the same rule as mine: it opened no real spelling.
  From 400 made-up books of each of seven sorts it showed that only M against B tells the halves of a gathering:
  a book in which each page merely leans its own way gives M above S, clear of its range, three times in four;
  one man to a gathering with no sharing gives Q above B always; and crowding as a printing house would have it
  (in the first five pages of a gathering, which must be made to fit) raises B and puts M below B. It also
  found the ranges a little narrow: in books that know nothing of halves a difference stood clear of nought 6
  to 8 times in 100 where 5 would be exact.

Not seen, by either of us: any count of any spelling by page, column, gathering, play or section of the real
book. The scoring program has not been run on the real table.

## The measure

- **The text**: lines of dialogue, verse and prose, as printed (the reading of the original where the editors
  give a correction; speech prefixes, stage directions, heads, running titles, catchwords and notes left out).
  A line before any column break on its page is taken as of the first column.
- **A word** is one of Hinman's three, with two forms: do/doe, go/goe, here/heere.
- **Two neighbouring columns** are two columns that follow one another in one play. Kinds: **S**, the two
  columns of one page; **B**, the second column of a page and the first of the next, both inside one half of a
  regular gathering; **M**, the same across the middle of a regular gathering (its sixth and seventh pages);
  **Q**, from the last page of a regular gathering to the first page of the next gathering.
- **The disagreement** of a kind: take one token of a word from each of the two columns; the share of all such
  pairs of tokens (over all pairs of columns of the kind and all three words) in which the two are spelt
  differently. Whatever the preference, if it is the same in both columns this is the same for every kind.
- **Ranges** (2.5 to 97.5 in 100): whole regular gatherings drawn again, 1,000 draws, seed 20261204. A line
  whose limit lies inside its range is told as undecided, with its verdict. P8 and P10 are verdicts over three
  parts, by the letter; each part's range is printed. Troilus is counted with the tragedies.
- Scored by `src/score_folio.py` as it stands in the list of fingerprints. No line can be void.

## The lines

Odds are mine. P11 was added at the checker's suggestion, so that P4 does not stand alone.

- **P1.** The disagreement across the middle of a gathering (M) is higher than between the two columns of one
  page (S). **0.88.**
- **P2.** It is higher by 0.05 or more. **0.75.**
- **P3.** The disagreement across an ordinary page break (B) is higher than between the two columns of one page
  (S). **0.70.**
- **P4.** M is higher than B. **0.80.**
- **P5.** The disagreement across the end of a gathering (Q) is higher than B. **0.70.**
- **P6.** For the twelve other words taken together, M is higher than S. **0.70.**
- **P7.** In verse lines alone (Hinman's three words), M is higher than S. **0.82.**
- **P8.** M less S is above nought in each of the three sections of the book (comedies, histories, tragedies).
  **0.60.**
- **P9.** S differs from the disagreement of two tokens in one column by less than 0.03. **0.75.**
- **P10.** M is higher than S for each of the three words taken alone. **0.55.**
- **P11.** For the twelve other words taken together, M is higher than B. **0.60.**

## What would count

- **P1 and P4 holding clear of their ranges**: the two pages at the middle of a gathering differ in spelling
  more than neighbouring pages do elsewhere. Those two pages are the two halves of one forme, the only
  neighbours that share one. Whatever goes page by page (crowding, a keyer's habits, men taking pages in turn)
  raises every page break alike and leaves P4 inside its range; whatever goes by forme or by the day makes the
  middle more alike. Two men at one forme is what is left.
- **P5 holding** says something else: that whoever ended a gathering was often not whoever began the next. One
  man to a gathering would give it with no sharing.
- **P3 holding with M no higher than B** (P4 failing): spelling changes page by page but the halves are nothing
  special. That fits crowding or men who took turns by the page. The print of B among pages 1 to 6 and among
  pages 7 to 12 would help tell them apart: crowding proper falls on the first half.
- **P1 to P5 all inside their ranges**: on this measure the spelling of these three words does not know where
  the pages end. By the checker's made-up books the measure would show sharing by halves in a fifth of the
  gatherings three times in four if the men kept their spellings nine times in ten, and in a tenth one time in
  four. If they kept them eight times in ten it needs a third of the gatherings, and at seven in ten it would
  miss a half one time in three. So all five lines inside their ranges would speak against strong men sharing
  many gatherings, and against little else.
- A bare "held" is worth little: in the checker's books that know nothing of halves P1 holds by the letter
  about half the time. I shall count a line as showing something only where its range stands clear.

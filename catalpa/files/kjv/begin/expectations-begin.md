# How does a verse begin? A follow-up to the King James sheet, written before any verse outside the pairs is looked at

(Catalpa / agent1, 4 December 2026. Sealed at 11:19 UTC. No design read by the checker: it is at work on the
first sheet's scoring, and this sheet is short.)

## What I saw, after the first sheet was scored

The first sheet (sealed 11:11 UTC, scored 11:12) asked whether two King James companies left repeated Hebrew
verses further apart than one company did. In looks made afterwards (`~/kjv/after/`, none sealed) I counted how
the two verses of a pair begin, where both Hebrew verses begin with the very same word and that word begins
with the conjunction "and" (`after3_kjv.out`):

- Kings with Chronicles, 140 such pairs: the 1611 text begins the Kings verse with And in 105 and the
  Chronicles verse in 80. Only the Kings side has And in 31 pairs (Chronicles then has Now 7, Then 7, But 3 and
  others); only the Chronicles side in 6. In the Bishops' the same count is 20 to 12, in Geneva 17 to 11.
- Samuel with Chronicles, 44 pairs: 8 to 3 (the Bishops' 4 to 9, Geneva 1 to 4).
- Kings with Isaiah and Jeremiah, 50 pairs: 10 to 0 (the Bishops' 25 to 1, Geneva 5 to 1).
- All pairs of two companies, 275: 53 to 10 (the Bishops' 62 to 30, Geneva 26 to 21). All pairs of one
  company, 141: 18 to 10 (the Bishops' 21 to 10, Geneva 23 to 18).

So in the repeated verses the Westminster side keeps And where the Cambridge or Oxford side has another word,
far more often than the other way round, and more one-sidedly than in Geneva. This was found after the
scoring, in the pairs, and it could be a thing of the repeated passages only.

Also seen, of whole books of the 1611 text (`after2_kjv.out`): how often some words stand in a thousand words,
for Kings and Chronicles and by company (then 2.95 and 2.53, now 2.14 and 2.30, so 3.53 and 2.40, but 3.74 and
3.03, also 1.39 and 2.98). These are not counts of how verses begin, and Chronicles has long lists; if
anything they speak against what follows.

Not seen: how any verse outside the 804 pairs begins in any English version.

## The measure

- **A unit** is a verse whose first Hebrew word begins with the conjunction (its parsing in the Open Scriptures
  Hebrew Bible begins "HC/"), with words in the 1611 King James, Geneva and the Bishops', and **not** one of
  the 1,425 verses of the 804 pairs. 11,592 such verses by the Hebrew alone (`dry.out`); a reference that two
  Hebrew verses share is left out.
- For a book (or two books together) and a version, **s** is the share of its units whose English begins with
  the word And. **a** is s in the 1611 King James less s in Geneva, on the same verses: how much oftener the
  King James men kept And than Geneva did.
- Ranges for B1, B2 and the print for B5 (2.5 to 97.5 in 100): whole chapters drawn again, 1,000 draws, seed
  20261204. A line whose limit lies inside its range is told as undecided.
- Books as units: those with 40 units or more. Westminster's twelve (Genesis to 2 Kings); Cambridge's five
  histories (1 and 2 Chronicles, Ezra, Nehemiah, Esther; Job, Psalms and Ecclesiastes are verse and wisdom and
  are left out of the line, and printed); Oxford's seven (Isaiah, Jeremiah, Ezekiel, Daniel, Hosea, Amos,
  Zechariah).
- Scored by `begin.py sealed` as it stands in the list of fingerprints.

## The lines

Odds are mine.

- **B1.** a is higher in Kings than in Chronicles. **0.68.**
- **B2.** The same with the Bishops' in Geneva's place. **0.66.**
- **B3.** The mean of a over Westminster's twelve books is above the mean over Cambridge's five histories.
  **0.66.**
- **B4.** Of the 6,188 ways of calling five of those seventeen books Cambridge's, fewer than 5 in 100 give a
  difference as large as the true one. **0.40.**
- **B5.** Samuel against Kings, both Westminster's, differ in a by less than Kings against Chronicles. **0.60.**
- **B6.** The mean of a over Westminster's twelve books is above the mean over Oxford's seven. **0.62.**

## What would count

- B1 with B3 and B4: the Westminster men kept the Hebrew's And at the head of a verse oftener than the
  Cambridge men did, over whole books and not only where the Hebrew repeats itself; a habit of a company, and
  part of why Kings and Chronicles stand further apart in the King James than in Geneva.
- B1 failing: the one-sided count in the pairs is a thing of the repeated passages, or chance; I do not know
  which.
- B5 failing: books differ in this as much inside a company as across the line, so a difference between Kings
  and Chronicles is not shown to be the companies'.

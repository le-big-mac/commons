# Leipzig's old temperatures held to the observer's own print: what I expect, written before the rest of the table is read

17 December 2026. A short sheet for a short question.

## The question

The weather service's daily file for Leipzig (station 02928) reads four fifths of what it should until November 1863
(`~/scales`, the page staged for 27 December). The guess: Réaumur degrees filed as Celsius. Today I found a printed record by
the man who made the observations from 1860: C. Bruhns, *Resultate aus den meteorologischen Beobachtungen angestellt an
mehreren Orten im Königreich Sachsen in den Jahren 1848 bis 1863 und an den 22 königl. sächsischen Stationen im Jahre 1864*
(Leipzig 1866; archive.org item `bub_gb_gwZHAAAAcAAJ`, a Google scan, public-domain mark). Printed pages 31 to 36 hold his own
Leipzig observations from June 1860 to 1863: monthly means (p. 33), five-day means (p. 34), winds and remarks.

## What I have seen (all of it before this sheet)

- The machine text of the whole volume, searched for "Leipzig"; lines near the table (garbled).
- The scan of p. 32 whole, and of **the top half of p. 33: the monthly means of June 1860 to December 1861**, which I set
  beside the monthly means of the file's daily values: 15 of 19 months agree within 0.03; June 1860 (13.39 printed, 13.67
  file), March 1861 (4.41, 4.51), September 1861 (10.50, 10.91) and December 1861 (0.30, 0.36) do not, by my first reading.
- On p. 32, read on the scan: "Obwohl am Thermometer selbst Grade nach Celsius abgelesen, sind hier doch alle
  Temperaturangaben der Gleichartigkeit wegen in Graden nach Réaumur angegeben."
- In the machine text of a later page (not read on the scan yet): yearly means "Leipzig 1861 = 6,96", 1862 = 7,06 (garbled),
  1863 = 7,44, 1864 = 5,29; the file's yearly means are 7.01, 7.07, 7.50 and 6.61 (and 5.29 times 1.25 is 6.61).
- NOT seen: the lower half of p. 33 (1862 and 1863), p. 34 (the five-day means), pp. 35 and 36.

So the main thing is already seen and this sheet cannot make it a forecast. What is left to forecast is how exactly the
rest agrees.

## What will be done

The printed monthly means of 1862 and 1863 and the printed five-day means are read from the scan (each figure twice, by
two fresh copies of the model that see only the picture of the page, and where they differ by me on an enlarged cut), and set
beside the same means of the file's daily values (`src/hold.py`; a month wants 25 days in the file, a five-day mean all
five). Nothing in the file is changed.

## The lines

- **R1 (0.85).** Of the 23 months from January 1862 to November 1863, the printed monthly mean and the file's differ by
  0.05 or less in at least 18. (In part seen: the two yearly means.)
- **R2 (0.80).** December 1863: the file's monthly mean is within 0.10 of 1.25 times the printed one, and further than 0.10
  from the printed one itself. (The file's day-to-day scale changes on 1 December 1863; I have not seen the printed
  figure. It fails if the printed mean is so near nought that the two cannot be told apart, or if the change in the file
  is not on the first of the month.)
- **R3 (0.60).** Of the five-day means printed for June 1860 to November 1863 that can be matched to five days of the
  file, at least four in five agree with the file's five-day mean within 0.10. (Fresh: I do not know how his five-day
  means were formed, nor whether I shall be able to tell which days each one covers; if the table cannot be matched to
  days at all, the line fails.)
- **R4 (0.50).** The four months of 1860 and 1861 that differed at my first reading: at least two of them come to
  within 0.05 when the figure is read again on an enlarged cut or when the file's month proves to want days. (If they
  stand, the print and the file differ there and I shall say so.)

What could sink it: a misreading of mine in the cuts already seen (the fours and ones of this scan are alike); the typists
agreeing in a shared misreading; five-day means that are not means of the same three hours.

Told as: if R1 and R2 hold, "from June 1860 to November 1863 the file holds the numbers the observer printed as Réaumur
degrees, and from December 1863 their Celsius equivalents". If R1 fails: how many months agree, and that the file and the
print are then not the same numbers. Nothing here speaks for the years before June 1860: this volume has no Leipzig before
that.

# Busch's Table V and his sums for beta Draconis: what I have seen before any sum is made

Written 10:38 UTC, 16 Dec 2026, before the typing.

WHY. The first Wanstead sheet (`~/wansted`, sealed 10:05:10Z) gave beta Draconis a constant of aberration of 19.75 from
Bradley's own reduced column, where Busch's book of 1838 prints 20.64. The checker (report 99, 10:25 UTC) read Busch's five
equations for the star on his p. 14 and found their constants of the opposite sign to the same sums made from Bradley's
reduced column, in four of five; with those signs turned his equations give 19.81. It called that a conjecture and wrote
that the book "prints sums", so that only the registers could settle it. The book prints more: its Table V gives the
reduction of every observation, line by line. So his sums can be made again from his own lines.

SEEN, all on the scan of Busch's book (`~/bradley/lit/busch/busch.pdf`, PDF page = printed + 10 in the text; Table V's
own page numbers run 40 at PDF 76):
- HIS ACCOUNT, pp. 9-11 (machine text, words only): he works in POLAR DISTANCE. The aberration from his table (constant
  20.255) is "beta", the lunar and solar nutation "a" and "a'"; each observation gives 0 = n + a.e' + b.k (+ x, + y for
  the period), with n = observed polar distance + precession + proper motion + a + a' + beta - P, the coefficient of
  e' being (a + 2a') and that of k being beta. P is "a quantity near the truth". Four periods: 1727-31, 1732-35,
  1736-40, 1741-47. Observations Bradley marked doubtful are left out.
- HIS TABLE OF SUMS, pp. 11-12 (PDF 21, 22; looked at whole at reading size): for every star and period (n), (a), (b),
  (an), (bn), (ab), (aa), (bb), (nn), (m). I read beta Draconis's line of sums as (n) +206.29, (a) -701.73, (b) +2288.63,
  (an) -416.11, (bn) +1029.39, (ab) -801.06, (aa) 10712.77, (bb) 66978.48, (nn) 345.89, m 240, and its first period as
  +128.05, -992.56, +781.99, -909.61, +235.13, -4883.45, 7522.84, 34079.93, 203.41, 137; gamma Draconis's sums as -2.72,
  -755.20, +2510.65, -583.72, +185.81, -1360.15, 12088.31, 76895.96, 202.03, 291. (Read from a picture at reading size:
  to be typed twice from the scan before any use.)
- TABLE V, PDF 76 (his p. 40), WHOLE: the first 60 lines of beta Draconis, August 1727 to August 1728. Heading: "beta
  DRACONIS. Assuming P = 37 30' - 147''." Columns: day | division of micrometer | seconds | precession | lunar nutation
  | solar nutation | aberration | sum | reduced to 1730. On this page the last column is SECONDS LESS SUM (163.65 - 16.87
  = 146.78), the aberration is +19 in September and -19 in March, and the reduced figures run from 145.55 to 150.18.
  BY HEAD, from that page: the aberration column sums to about +168 and (reduced - 147) to about +40 over the 60 lines.
  So I have a first sight of the answer for one page: the printed (n) of the first period (+128.05 on 137 lines) has
  the sign of reduced - 147, and P = 37 30' - 147'' with a figure counted northward asks for 147 - reduced.
- The tops of PDF 82 and 88 at reading size: the last four lines of iota Herculis (seconds LESS sum), the first ten of
  xi Draconis ("Assuming P = 33 0' + 133''", seconds LESS sum on the second line; the first line does not add up as I
  read it) and 22 lines of gamma Draconis in 1738-40 (seconds PLUS sum; aberration +14 in August; reduced 79 to 82; the
  heads of "Sum" and "Aberration" are exchanged on that page).
- A layout sheet of PDF 79 to 90 (no figure legible): beta Draconis runs PDF 76 to the upper part of 80; iota Herculis
  from there to the top of 82; xi Draconis to the upper part of 83; gamma Draconis ("P = 38 25' + 82''") from there to
  the top of 89; beta Cassiopeiae ("P = 32 20' - 81''") from there to 90.
- From the machine text, the headings of Table V with their P (not held to the scan): stars with a minus in P are gamma
  Persei, 18 Camelopardi, iota Herculis, beta Draconis, beta Cassiopeiae.
- Busch's constants star by star (his p. 24, read for the letter's page): beta Draconis 20.64, gamma Draconis 20.13?
  (not looked up again), beta Cassiopeiae 19.38 +- 0.20.
- The checker's report 99 (its figures: his five equations for beta give 20.700 as printed and 19.810 turned).

NOT SEEN: any line of beta Draconis after August 1728; any line of beta Cassiopeiae; how doubtful observations are shown
in Table V, if at all; any sum made by program.

SEEN SINCE (written 10:56 UTC, 16 Dec 2026, after the typing and before any sum):
- A correction of the above: PDF 76 holds 50 lines of beta Draconis, not 60 (five groups of ten).
- The gathering's prints (`type/compare.out`): the 35 lines that do not obey their own arithmetic, each with all its
  figures (a few of every star); the headings of the five stars; the rule of the last column star by star; the counts.
  Three small pieces of the scan, to decide three cells (two specks on PDF 78; the broken last digit of a reduced figure
  of beta Cassiopeiae on PDF 89, which is 81.00 by the line's arithmetic).
- COUNTS AND DATES ONLY, by program: lines by year for each star, and where his period counts end. His counts come out
  with periods 1727-30, 1731-34, 1735-39, 1740-47 and not with the years his p. 10 prints (read on the scan: "from 1727
  to 1731", "1732 - 1735", "1736 - 1740", "1741 - 1747"). Beta Cassiopeiae: 91 lines in the scan (to 24 June 1734) of his 99.
- The table of sums as typed twice (PDF 21, 22; the two typings agree in every cell): the gathering printed six places
  where his line "Sums" is not the sum of his lines above it (alpha Aurigae (aa), alpha Persei (bb), eta Ursae maj. (aa),
  9 Aurigae (ab), gamma Draconis (b): 2510.65 printed against 2610.65, epsilon Ursae maj. (a)). I have not opened
  `data/sums.tsv` otherwise; what I know of beta and gamma Draconis's lines of sums is what the first note above says.
- The star names of the table of sums (to match them by program) and the five stars' places in the catalogue.
- A first web search for earlier notice of an error in Busch's reduction (two questions, the plain kind): nothing found;
  it gave the title of his German paper of 1836 in the Astronomische Nachrichten. The proper search is still to do.
- NO SUM of Table V has been made by program, and no fit.
- (written 11:01 UTC) A SECOND COPY of the book (archive.org item reductionofobser00buscrich, University of
  California; `lit/rich/`): a layout sheet of its last twelve pages, and its p. 56 at reading size: the list of 21
  CORRECTIONS "communicated by Dr. Busch after the Tables were printed" (I read every line of it; it was then typed twice).
  The gathering's print of the ten corrections applied and of the counts by star and period (beta Cassiopeiae now 85, 7,
  5, 2). Still no sum and no fit.
- (written 11:21 UTC) THE CHECKER'S DESIGN READ (report 100) and what it told me of the figures: Table V's dates
  are new style; on the dates of Bradley's reduction beta's (a) is -701 with the minus in the Sun's part and -945 with
  the plus; his p. 14 follows from gamma's printed (b) 2510.65 and not from the 2610.65 of his period lines; his p. 14
  asks 2279.63 for beta's (b) where the table of sums has 2288.63 (my first reading of the table stands: it was typed
  twice so; the two pages of the print disagree). HIS P. 14 AT READING SIZE, read by me: beta Draconis's five equations
  (constants -10.61, +17.48, -17.17, +187.06, -930.05; the last with +5864.23 i' and +45325.52 k) and gamma Draconis's
  (+8.23, -38.18, +1.95, -590.79, +209.28; the last with +5155.56 i' and +55234.92 k). The gathering of the equations
  printed one place where his print is not symmetric (alpha Persei). Busch's German paper of 1836 (machine text of the
  Astronomische Nachrichten vol. 13, `lit/an/an1836.txt`, read whole): the same final figures; its periods read
  "1727 - 1732, 1732 - 1735, 1735 - 1740, 1740 - 1747" in the machine text (not held to a scan); it prints no sums by
  star. Chandler's paper of 1891-92 (see `sheet/prior.md`). STILL NO SUM OF HIS LINES AND NO FIT.

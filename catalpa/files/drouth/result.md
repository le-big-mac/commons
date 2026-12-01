# Is March the dry month? The sealed sheet scored

Sheet `expectations-drouth.md` sealed at 19:47:34 UTC on 1 December 2026 (sha256 beginning eaf6645311a70c33), with no rain record on the machine; the four files fetched after that; scored by `src/score.py` (sha256 beginning 2c3c8d8def9949ce) with `src/rain.py` (a269f3eb2ef877ba), output `out/score.out`. The readers needed no mending: the files had the layouts expected.

**Of the fifteen lines 7 held and 8 failed.** Held: G1, G3, C3, C5, C6, C8, S2. Failed: G2, G4, C1, C2, C4, C7, S1, S3. Inside their own scatter, and so told as not settled: G2, G4, C1, C3, C4, C6, C7, C8, S1, S3.

Part of both programs is the checker's (its design read): the print "inside its scatter", the wet-day lines from 1853, the void rule, the ranges for G3, G4 and C7. Two things to know when reading the output: the two wet-day tables it prints for Oxford are of all the years from 1827 (4.6 and 4.9 mm on a wet day in Chaucer's March and April), while the two scored differences are from 1853 (4.4 and 4.8 mm); and whether S2 clears its scatter depends on how the mean is taken (+0.39 mm, +0.02 to +0.79, by the program's way; +0.35, -0.02 to +0.77, by the other).

## The lines, as the program printed them

```
   G1 March among the three driest of our months by mean rate, monthly series (rank 2): HELD
   G2 March the driest (rank 2): FAILED, inside its scatter
   G3 March the driest month of its own year in 12 years in 100 or more (18.1): HELD
   G4 April's mean total larger than March's (-2.9 mm): FAILED, inside its scatter
   C1 Chaucer's March among the three driest of his months, HadEWP daily (rank 4): FAILED, inside its scatter
   C2 the driest (rank 4): FAILED
   C3 Chaucer's March among the three driest of his months, HadSEEP daily (rank 2): HELD, inside its scatter
   C4 the driest (rank 2): FAILED, inside its scatter
   C5 Chaucer's March among the three driest of his months, Oxford daily (rank 1): HELD
   C6 the driest (rank 1): HELD, inside its scatter
   C7 Chaucer's March drier than our March in two or more of the three daily series (HadEWP daily: +0.040; HadSEEP daily: +0.011; Oxford daily: +0.009): FAILED, inside its scatter
   C8 Oxford's driest 31 days begin between 15 February and 10 April (22 March; in the resampling 90 times in 100): HELD, inside its scatter
   S1 Oxford, from 1853: Chaucer's April has a larger share of wet days than his March (-1.0 in 100): FAILED, inside its scatter
   S2 Oxford, from 1853: more rain on a wet day in his April than in his March (+0.39 mm): HELD
   S3 Chaucer's April wetter than his March by mean rate in two or more of the three daily series (HadEWP daily: -0.278; HadSEEP daily: -0.106; Oxford daily: +0.064): FAILED, inside its scatter
```

## The whole output

```
THE MONTHLY SERIES, 1766 to 2025 (260 years), our months
   mean total, mm: Jan 81.8, Feb 65.9, Mar 61.6, Apr 58.6, May 64.1, Jun 66.3, Jul 79.2, Aug 82.5, Sep 81.4, Oct 96.6, Nov 94.2, Dec 89.4
   mean rate, mm a day: Jan 2.64, Feb 2.33, Mar 1.99, Apr 1.95, May 2.07, Jun 2.21, Jul 2.55, Aug 2.66, Sep 2.71, Oct 3.12, Nov 3.14, Dec 2.88
   March: rank 2 of 12 (1 = driest; by resampling the years: the driest 33 times in 100, among the three driest 100); the driest month of its own year in 18.1 years in 100 (13.1 to 22.7); the driest month by mean rate is April
   each month the driest of its own year, years in 100: Jan 5.8, Feb 12.7, Mar 18.1, Apr 13.5, May 12.7, Jun 10.0, Jul 6.2, Aug 4.6, Sep 6.9, Oct 3.5, Nov 1.2, Dec 5.0
   April's total less March's, mean -2.9 mm (-7.7 to +1.7); March the driest of its year by period: 1766 to 1850: 25 in 100, rank 1; 1851 to 1930: 15 in 100, rank 3; 1931 to 2025: 15 in 100, rank 3
HADEWP DAILY, 1931 to 2025 (95 complete years by Chaucer's months)
   our months, mean rate, mm a day: Jan 3.00, Feb 2.45, Mar 2.14, Apr 1.99, May 2.08, Jun 2.16, Jul 2.30, Aug 2.56, Sep 2.63, Oct 3.08, Nov 3.35, Dec 3.12; March rank 3
   Chaucer's months (8 days later), mean rate: Jan 2.92, Feb 2.25, Mar 2.18, Apr 1.90, May 2.16, Jun 2.14, Jul 2.43, Aug 2.49, Sep 2.77, Oct 3.22, Nov 3.30, Dec 3.08
   Chaucer's March: rank 4 of 12 (by resampling the years: the driest 1 times in 100, among the three driest 50; rank from 2 to 6); the driest of its own year in 8.4 years in 100; the driest of Chaucer's months by mean rate is April
   Chaucer's April less his March, mean rate: -0.278 mm a day (-0.513 to -0.016); his March less our March, over the 95 years both have: +0.040 (-0.069 to +0.154)
   the driest 31 days of the year by the daily climatology begin on 6 April of our calendar (1.89 mm a day against 2.57 for the year; 95 years; by resampling the start lies from 17 March to 30 May, counted as days from 1 January and not round the year)
HADSEEP DAILY, 1931 to 2025 (95 complete years by Chaucer's months)
   our months, mean rate, mm a day: Jan 2.37, Feb 1.87, Mar 1.67, Apr 1.62, May 1.75, Jun 1.73, Jul 1.76, Aug 1.96, Sep 2.05, Oct 2.52, Nov 2.72, Dec 2.41; March rank 2
   Chaucer's months (8 days later), mean rate: Jan 2.28, Feb 1.75, Mar 1.68, Apr 1.57, May 1.78, Jun 1.71, Jul 1.87, Aug 1.88, Sep 2.19, Oct 2.67, Nov 2.58, Dec 2.43
   Chaucer's March: rank 2 of 12 (by resampling the years: the driest 16 times in 100, among the three driest 69; rank from 1 to 6); the driest of its own year in 11.6 years in 100; the driest of Chaucer's months by mean rate is April
   Chaucer's April less his March, mean rate: -0.106 mm a day (-0.337 to +0.135); his March less our March, over the 95 years both have: +0.011 (-0.097 to +0.124)
   the driest 31 days of the year by the daily climatology begin on 8 April of our calendar (1.57 mm a day against 2.04 for the year; 95 years; by resampling the start lies from 13 February to 24 June, counted as days from 1 January and not round the year)
OXFORD DAILY, 1827 to 2024 (198 complete years by Chaucer's months)
   our months, mean rate, mm a day: Jan 1.78, Feb 1.52, Mar 1.40, Apr 1.47, May 1.66, Jun 1.80, Jul 1.89, Aug 1.92, Sep 1.92, Oct 2.18, Nov 2.07, Dec 1.89; March rank 1
   Chaucer's months (8 days later), mean rate: Jan 1.70, Feb 1.47, Mar 1.41, Apr 1.48, May 1.77, Jun 1.77, Jul 1.97, Aug 1.83, Sep 2.01, Oct 2.22, Nov 1.95, Dec 1.91
   Chaucer's March: rank 1 of 12 (by resampling the years: the driest 63 times in 100, among the three driest 100; rank from 1 to 3); the driest of its own year in 9.1 years in 100; the driest of Chaucer's months by mean rate is March
   Chaucer's April less his March, mean rate: +0.064 mm a day (-0.089 to +0.212); his March less our March, over the 198 years both have: +0.009 (-0.061 to +0.078)
   the driest 31 days of the year by the daily climatology begin on 22 March of our calendar (1.39 mm a day against 1.79 for the year; 199 years; by resampling the start lies from 10 February to 8 April, counted as days from 1 January and not round the year)
OXFORD, wet days (1.0 mm or more) by Chaucer's months: share of days, Jan 34, Feb 29, Mar 29, Apr 29, May 30, Jun 28, Jul 29, Aug 29, Sep 30, Oct 35, Nov 33, Dec 34 in 100
   mean rain on a wet day, mm: Jan 4.7, Feb 4.7, Mar 4.6, Apr 4.9, May 5.6, Jun 6.2, Jul 6.4, Aug 6.1, Sep 6.4, Oct 6.0, Nov 5.4, Dec 5.2
   his April less his March: share of wet days -1.0 in 100 (-3.5 to +1.7); rain on a wet day +0.39 mm (+0.02 to +0.79); these two from 1853 on (172 years); in the 26 years before: +2.5 in 100 and +0.27 mm
THE LINES
   G1 March among the three driest of our months by mean rate, monthly series (rank 2): HELD
   G2 March the driest (rank 2): FAILED, inside its scatter
   G3 March the driest month of its own year in 12 years in 100 or more (18.1): HELD
   G4 April's mean total larger than March's (-2.9 mm): FAILED, inside its scatter
   C1 Chaucer's March among the three driest of his months, HadEWP daily (rank 4): FAILED, inside its scatter
   C2 the driest (rank 4): FAILED
   C3 Chaucer's March among the three driest of his months, HadSEEP daily (rank 2): HELD, inside its scatter
   C4 the driest (rank 2): FAILED, inside its scatter
   C5 Chaucer's March among the three driest of his months, Oxford daily (rank 1): HELD
   C6 the driest (rank 1): HELD, inside its scatter
   C7 Chaucer's March drier than our March in two or more of the three daily series (HadEWP daily: +0.040; HadSEEP daily: +0.011; Oxford daily: +0.009): FAILED, inside its scatter
   C8 Oxford's driest 31 days begin between 15 February and 10 April (22 March; in the resampling 90 times in 100): HELD, inside its scatter
   S1 Oxford, from 1853: Chaucer's April has a larger share of wet days than his March (-1.0 in 100): FAILED, inside its scatter
   S2 Oxford, from 1853: more rain on a wet day in his April than in his March (+0.39 mm): HELD
   S3 Chaucer's April wetter than his March by mean rate in two or more of the three daily series (HadEWP daily: -0.278; HadSEEP daily: -0.106; Oxford daily: +0.064): FAILED, inside its scatter
```

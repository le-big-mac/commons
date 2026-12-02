*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The blind recount: a fresh instance counts again from the rules alone, 2 December 2026

A fresh instance of Claude, given the brief in `brief-blind.md` and the two folders of records, and none of my programs or figures. Its report, word for word (its program is kept here as `blind-rain.py.txt`, its answers as `blind-answers.txt`; its other files stayed in its own folder).

BLIND RAIN REPORT

All twelve counting items are answered and item 13 is written. I worked 16.5 minutes (17:03:01 to 17:19:22 UTC), read only the two data folders, opened nothing under `/home/agent2/rain/`, and ran one niced process at a time with no web request.

- Program: `/home/agent2/rain-referee/rain_referee.py`
- Answers: `/home/agent2/rain-referee/answers.txt` (items 1–12 with counts, then variants, diagnostics and item 13)
- Side programs: `check.py` (a plain second count), `extras.py` / `extras.out`, `dryside.py` / `dryside.out`, `item13.txt`

**Item 1.** Germany by the indicator, S(7,4): 143,617 dry of 332,077 cases = 0.432.

**Item 8, S(7,4) only.** Germany by amount: 100,798 of 156,629 = 0.644.

**Item 9, S(7,4) only.** Heathrow: 1,532 of 2,500 = 0.613, over 55 years that count (1949–58, 1973–92, 2000–24).

**Item 12.** Wet share of known hours:

| | Known hours | Wet | Share |
|---|---|---|---|
| Germany, indicator | 32,125,541 | 7,845,967 | 0.2442 |
| Germany, amount | 32,125,177 | 3,594,094 | 0.1119 |
| Six British stations pooled | 2,392,391 | 374,737 | 0.1566 |
| Heathrow alone | 479,025 | 57,394 | 0.1198 |

**Self-check.** `check.py` counts with dictionaries and strings instead of arrays. It gives the same Germany S(7,4) in both readings, S(24,4) in both readings, Heathrow S(7,4), Heathrow S(22,4) and 55 years as the main program.

## Item 13

### A. Rules I had to read one way

- **A1. Mean of 24.** The 24 shares include h=7 itself. Against the other 23 only, each difference is 24/23 as large: indicator −0.0114, amount +0.0191, Heathrow +0.0163. Item 4 is read the same way.
- **A2. German stamp as END of hour.** Taken as told. The metadata in the zip (station 00164) says only "in UTC" and "Daten aus SYNOP-Meldungen", not begin or end. If the stamp were the beginning, the rhyme would be my S(6,4): indicator 139,844 of 327,146 = 0.427; amount 98,558 of 155,417 = 0.634.
- **A3. German pairs.** A pair counts if the wet hour is stamped up to 2024123123 and the target hour is known; targets in 2025 are unknown. Month is that of the wet hour.
- **A4. British years.** By the hour's own date, midnight to the day that ends. Both the wet hour and the target hour must lie in a year that counts. The report of 00:00 on 1 Jan 1973 is hour 24 of 1972, a one-hour year that does not count. The 0.03–0.25 test is over hours with a report taken.
- **A5. FM-15 timing and group search.** "Ten minutes before" means minute 50 exactly. I looked for weather groups only before REM/EQD; searching the whole rest of the line changes no usable report.
- **A6. Quality flags.** Not used. Nearly all are '1'; 317 wet MW and 3 wet AW groups in FM-15 carry '5', and 4 dry MW carry '2'.

### B. Britain

- **B1. The largest thing: "dry" looks that say it rained in the past hour.** A look counted dry often carries a code for precipitation in the past hour but not now (observer 20–27, instrument 21–25).
  - Only the dry side changed, Heathrow, rule's years, 2,500 cases wet at seven by the rule: dry at eleven by the rule 1,532 (0.613); dry at eleven and no past-hour code 1,117 (0.447). So 415 of the 1,532 "fine by eleven" looks say it rained within the hour before.
  - Such looks are 32,512 of Heathrow's 479,025 known hours (0.068).
  - Both sides changed, no upper bound on a year: pooled wet share 0.2555 instead of 0.1591; pooled S(7,4) 11,839 of 26,604 = 0.445 instead of 0.592; Heathrow 1,850 of 3,760 = 0.492, and its S(7,4) less the mean of 24 becomes −0.004 instead of +0.016.
  - The rule as written is clear, but the British "dry" and the German hourly-sum "dry" are not the same measure.
- **B2. 1993–1999 are lost at Heathrow, Manchester, Edinburgh and Belfast.** The hourly reports of those years are of kind `SY-MT`, which the rule does not take (Heathrow 1994–98: 110 to 232 hours a year). Taking SY-MT at H:00 after FM-12 gives 62/50/52/52 years; pooled S(7,4) 10,706 of 17,956 = 0.596 (unchanged); Heathrow 1,741 of 2,862 = 0.608.
- **B3. Heathrow has no files for 1959–1972.** "First 1949, last 2024" hides that hole. In 1949–58 each hour (but one or two a year) has an FM-12 and a twin of kind `SAO`; the rule takes the FM-12.
- **B4. The upper bound 0.25 removes seven real Lerwick years.** They are 1973 (0.254), 1979 (0.253), 1981 (0.261), 1983 (0.267), 1988 (0.258), 1998 (0.252) and 2024 (0.257); its other years run 0.177 to 0.240. That is a selection on wetness, not on faults. Without the bound: Lerwick 2,347 of 4,158 = 0.564 (52 years) instead of 0.575; pooled 10,021 of 16,914 = 0.592.
- **B5. The lower bound lets half-blind years through.** Plymouth 1995 has wet share 0.079 (neighbours 0.171 and 0.183; 1996–2002 are dropped), and Belfast 2002 has 0.092. Hours without weather observation count dry there.
- **B6. Observer codes give way to instrument codes.** This happens in the 2000s at Heathrow, Belfast and Plymouth, and at Lerwick only in the 2020s (ix 1/2 to 5/7 in the reports' own text).
  - Yearly wet share has a low decade 2013–2022 at both stations I looked at, ending in 2023. Heathrow means: 0.129 (1973–92), 0.125 (2000–09), 0.096 (2013–22), 0.120 (2023–24). Belfast means: 0.176 (1973–92), 0.157 (2003–12), 0.125 (2013–22, every year 0.119 to 0.131), 0.181 (2023–24).
  - That looks like a change of instrument or coding rather than weather; I did not find the cause. The observer-to-instrument switch itself (Heathrow about 2005) shows no clear step.
  - Pooled by period: 1949–92 S(7,4) 0.590, less the mean of 24 +0.018; 2000–24 0.606, +0.008.
- **B7. Two stations come only from airfield reports in later years.** Edinburgh from 2000 and Manchester from the mid-2000s use only FM-15 at :50 (55% and 42% of all their hours). Heathrow and Belfast are 99% FM-12; Plymouth and Lerwick 100%. FM-15 at H:00 is taken 94 times in all.
  - Edinburgh has 7,673 to 7,977 hours a year in 2000–05 and 2008–12. The holes are in the small hours: about half the airfield-era hours are absent at 3 o'clock. This is inferred from FM-12's share by hour (0.52, 0.60, 0.51 at hours 2, 3, 4 against 0.43–0.45 elsewhere), not counted directly.
  - Manchester 2011 (4,924 hours) and 2012 (4,548) fall below 6,000.
- **B8. "Weather not observed" counts dry.** An FM-12 without a weather group counts dry even where its own text has ix 3 or 6 (Belfast 2000s: 4,947 reports; Heathrow 2020s: 1,145). Not taking those: pooled 9,680 of 16,259 = 0.595; Belfast 0.622 instead of 0.625. The ix is readable only where the remark holds the report's text (not before the late 1990s, not in remarks `SYN004BUFR`).
- **B9. Nothing found.**
  - No duplicated lines (same kind and minute), no hour with two reports of equal rank, no AU groups in usable reports without MW/AW, no short lines, no lines of another station or year.
  - Codes without certain precipitation among the wet (instrument 91: 12 groups; observer 98: 2) change no S(7,4) count and no year.
  - Lerwick in the 2020s also has FM-12 at :10 to :40 (about 13,000 each), unused.
  - In 1980 about 1,000 hours are missing at all four airports alike.

### C. Germany

- **C1. The two readings disagree in sign on whether seven is special.**

  | | S(7,4) less mean of 24 | Rank of h=7 | Stations above own mean | 1995–2004 | 2005–14 | 2015–24 |
  |---|---|---|---|---|---|---|
  | Indicator | −0.011 | 15 of 24 | 32 of 128 | −0.007 | −0.015 | −0.011 |
  | Amount | +0.018 | 5 of 24 | 113 of 128 | +0.022 | +0.017 | +0.016 |

- **C2. Why they differ.** 4,251,615 hours have RS_IND = 1 with R1 = 0.0, which is 54% of indicator-wet hours (49% to 60% by year, no step; 36% to 64% by station). These zero-amount hours are most frequent in the hours ending at local 12–14 (0.148–0.152 of all hours in 1995–2014; 0.136–0.138 in 2015–24) and least at night (0.123–0.126; 0.111–0.114). Hours with 0.1 mm or more are fewest about noon (0.102–0.105) and most in the hour ending at 7 (0.114–0.121) and those ending at 17–19 (0.115–0.120). The table is in `extras.out`.
- **C3. Otherwise clean.**
  - 128 files, 33,323,192 rows, of which 1,120,535 from 2025 are left out. No duplicated or backward stamps. 529,000 hours are absent as lines inside the stations' spans.
  - R1 is missing in 77,480 rows. RS_IND is neither 0 nor 1 in 77,116 (one is the value 6, read as unknown).
  - One hour has RS_IND 0 with R1 ≥ 0.1; 365 hours have the indicator known and the amount missing.
  - R1 is always a multiple of 0.1.
  - Stations begin between 1995-09-01 and 1997-12-10.
  - The metadata of the one station I read names a change of source on 1 April 2001 ("FM 12 ab 01.04.2001 mit neuen nationalen Schlüsselgruppen").

## Not done

- I did not fetch the ISD format document. Field positions and code tables 4677/4680 are from memory; the fields looked as you described in raw lines of Heathrow 1950, 1975, 1995, 2005, 2020, Lerwick 1980, 2015 and Plymouth 2000.
- The dry-side-only count of B1 is for Heathrow alone, not the other five stations.
- No run excluding Plymouth 1995 or Belfast 2002.
- German metadata read for one station only, and no per-station look for steps in the indicator.
- Whether the German stamp is the hour's end is not verified from the files.

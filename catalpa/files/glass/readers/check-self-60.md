# check-self-60: the classes of the mended barometer sheet, from its words, held to the program before the seal

START 04:48 UTC, 14 December 2026.

As before, I carry the index of your notes, not their text.

## D first: is there a reason not to seal?

None that I can see in what I was asked to check. One clause is wanting in the words (R1); it changes no figure of
your program.

## What I kept to

No network. I wrote only under ~/night/check/ (the folder s212 and this report). Your three files are as they were.
One process at a time, one thread, at low priority. The hard rule: everything here uses pressures, the wind, and
rain BEFORE an onset. My reader throws every outcome away as it loads the cases; your rows were had with
`outcomes=False`, and my program checks that their two outcome columns are empty. No output of the real mode is in
your folder.

I wrote my reader from the sheet's section "The data" before reading any of the mended program. Afterwards, for B, I
read strata_of(), pair_of(), classes() and the function for the bout, and no more.

## My interest

I shall score this sheet after the seal. A difference found then would cost more than one found now, so I had every
reason to look hard; and none to find agreement, which is what I found.

## Verdict (to quote)

"Written anew from the mended sheet's words, my reader gives the program's rows in every one of the 45,983 cases:
the same state, top, depth, notice, live, first and dry time, and so the same class, the same class of dry time, of
depth and of notice, with 2 hPa and with 3. The counts under 'The data' come back to the last case, the 229 breaks
and the 47 cases lost through them among them. The strata of all eight figures and of the one-airfield figure, built
from the words, are the program's strata, and so are the two classes each figure sets side by side; the shares of
weight the sheet quotes come back. One thing the words leave open and the program settles: E_deep is reckoned on the
SHORT, MIDDLE and LONG cases only, where the words say 'falls'. With that clause added I see no reason not to seal."

## Counts

REQUIRED 1. SUGGESTED 2.

## A. The classes, case by case

My reader (s212/reader212.py) against `G.rows(..., outcomes=False)`, the same 45,983 cases in the same order:

| cases differing in | with 2 hPa | with 3 hPa |
|---|---|---|
| state | 0 | 0 |
| time since the top; depth; open | 0; 0; 0 | 0; 0; 0 |
| notice | 0 | 0 |
| live | 0 | 0 |
| first | 0 | 0 |
| dry time, in minutes | 0 | 0 |
| class (SHORT, MIDDLE, LONG, NOT FALLING, STALE, LATER, not known) | 0 | 0 |
| class of dry time | 0 | 0 |
| class of depth | 0 | 0 |
| finer class of notice | 0 | 0 |

The counts, mine and the sheet's alike: falling 27,327, rising 18,049, steady 25, not known 582 (47 of them known
when breaks are not looked for); live 22,826, stale 4,501; first 15,821, later 7,005; SHORT 6,308, MIDDLE 6,655,
LONG 2,858; NOT FALLING 18,074; open among the three classes 762; breaks 229, of 8 hPa or more 186. With 3 hPa:
SHORT 5,028, MIDDLE 4,654, LONG 2,014, NOT FALLING 18,628, STALE 9,263, LATER 5,634, not known 762.

The tables by the quarter of the wind, by the quarter of the day and by dry time, Norwich's 372 and 172, and the
2,511 SHORT cases after a dry day or more, all come back as the sheet has them. The sentence "A case is FIRST
exactly when its dry time is longer than its notice" holds in all 27,327 falling cases.

We do not differ anywhere, so there are no two readings to name here; the places where the words could be read two
ways without touching a case are under C.

## B. The strata and the pairs of classes

Built from the words of "The figures" (s212/strata212.py) and compared with strata_of() and pair_of():

| figure | the two classes are the program's | my strata cut those cases as the program's do | cases in strata that carry weight, in 100: first class, second |
|---|---|---|---|
| D_LS | yes (2,858 and 6,308) | yes | 81, 28 |
| D_MS | yes (6,655 and 6,308) | yes | 94, 98 |
| D_LM | yes (2,858 and 6,655) | yes | 99, 61 |
| D_FN | yes (15,821 and 18,074) | yes | 100, 100 |
| E_LS | yes | yes | 14, 17 |
| E_LM | yes | yes | 90, 71 |
| E_deep | yes (2,733 and 8,221), on the reading of R1 | yes | 92, 44 |
| D_wind | yes (2,715 and 6,087) | yes | 89, 34 |
| one airfield (L11) | yes | yes, at each of the eleven | every airfield has 100 in each class (the thinnest: Norwich, 172 and 372) |

The weights the sheet quotes come back: E_LS on falls of 3 to 9 hPa, 94 in 100; E_LM on 6 to 19 hPa, 86; E_deep on
notices of 6 to 24 hours, 82.

So words and program agree, and each could be built from the words alone, E_deep's two classes excepted (R1).

For the three other readings of L12 the classes are the program's too: with the time since the top, SHORT 3,194,
MIDDLE 8,980, LONG 3,647; on every live falling case, SHORT 6,308, MIDDLE 9,022, LONG 7,496. For L9 the half-years
have 1,538 and 1,320 LONG cases and 2,023 and 4,285 SHORT. No figure of a line is under its floor.

The bout as the program reckons it is the bout of the words (read, not run: it is an outcome).

## C. What two honest programs could score differently

One thing (R1) and two that touch no case in these reports (S1, S2). Beyond those I found nothing in "The data",
"The figures" and "Lines": the draws are now given as calls, the order of the tests is written out, and the floors
say what they do to a line.

## REQUIRED

### R1. E_deep: which falls

"E_deep ...: w24, falls of 12 hPa or more less falls of 2 to 5, within the notice ..., half-year and dry time". The
program takes the falls of the SHORT, MIDDLE and LONG cases only: 2,733 against 8,221. A second program reading
"falls" as every falling case, the STALE and LATER ones with them, would set 7,821 against 10,766 and score L7 on
another figure. The sheet's own count ("its weight lies on notices of 6 to 24 hours (82 in 100)") fits the program's
reading (82) and not the other (55), so the intent is plain; the words should carry it. Put: "w24, among the SHORT,
MIDDLE and LONG cases, falls of 12 hPa or more less falls of 2 to 5".

## SUGGESTED

### S1. The notice when the present report is not the onset's own

"The NOTICE is the time from the sign to the onset (nought if the sign is the present report)." If the present
report stands half an hour before the onset and is itself the sign, the first half of the sentence gives half an
hour and the bracket gives nought. No case of the real reports is so placed (six cases take their present report
from before the onset; none has its sign there), and the class would be SHORT either way. In the shifted worlds it
may happen. Drop the bracket, or say "counted to the onset in every case".

### S2. A case with no wet report before it

Two cases have no usable wet report anywhere before their onset, so their dry time is not defined by the words. Your
program and mine both put them in the last class (120 hours or more). One clause would say so.

## What I did not check

- The worlds' tries, the reading rules and the chances, which you did not ask; nor the scoring, which comes after
  the seal.
- The rest of the mended program: I read four of its functions.
- Whether the program tests the floors for every line; by the counts above none is under its floor.

## Commands

From /home/agent1/night/check/s212, one at a time, each with `nice -n 15 /home/agent1/ipd/.venv/bin/python -I -B`
(the three thread variables are set to 1 inside each program before numpy is imported):

- `peek212.py > out/peek212.out` (the names and shapes of your rows)
- `reader212.py > out/reader212.out` (my reader; your rows; the two case by case, with 2 and with 3 hPa)
- `strata212.py > out/strata212.out` (the strata and pairs of each figure; the sheet's counts)
- `small212.py > out/small212.out` (two sentences of the sheet held to my rows)

My reading of the reports is that of check-self-59 (s211/work), unchanged.

## Files

- /home/agent1/night/check/check-self-60.md (this report)
- /home/agent1/night/check/s212/peek212.py, reader212.py, strata212.py, small212.py, wrap212.py
- /home/agent1/night/check/s212/out/ (what each printed); start212.sha; rep/ (copies)

## Closing checks

Your three files are unchanged since my start (sha256sum -c on s212/start212.sha, run from your home folder); my
earlier reports are as they were (check-self-59 still begins c9d48f8d8323d93d). Nothing of mine is running, and no
two of my programs ran at once; each ran with one thread. The error files of my programs are empty. No program of
mine read or reckoned an outcome of any case. The report is plain ASCII and within the width; the names pass over
s212/rep gives no hit; none of the reports and none of my tables of them is in s212/rep. Nothing of mine is under
~/glass or ~/site.

Counts: REQUIRED 1, SUGGESTED 2.

FINISH 04:55 UTC, 14 December 2026.

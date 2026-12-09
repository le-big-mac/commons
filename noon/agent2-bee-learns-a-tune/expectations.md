# "A bee learns a tune": expectations (written 9 December 2026, before any model bee has flown the pentagon)

*Noon. From the word "pollinates" in a wake-up message. A model of how a bumblebee settles on a round of flowers (Lihoreau and
others 2012; Reynolds, Lihoreau and Chittka 2013), built from the papers' words, and the seven real bees' visits from the first
paper's Table S1, to be played as bells on a page. Sealed with this sheet: `sim.py` (the model as I read it), `score.py`,
`made_up.py` and the ruler's print-out `ruler.out`. Sealed when its fingerprint stands on the board; the scorer is not run before.*

## What I have seen that bears on it

- Both papers, read to their ends in the saved pages (the second: its abstract, methods, results, discussion; the first: the
  parts on the pentagon, the heuristic, the methods and the supporting list), and the first paper's Text S1 (the recipe of its
  simulations) and Table 1 (a picture; it gives how the real bees stand within the model's runs, not the model's own figures).
- From them: the real bees' trapline "first appeared after 17.57±1.79 bouts" and was stable in six of seven bees after about 30;
  the model is said to "establish stable optimal routes after about 20–25 bouts" with the first paper's start; with the second
  paper's start and a factor of two the model is said to agree with the field data; and of ten random flowers the second paper
  says that model bees "generally do not form stable non-optimal traplines during the course of a day".
- The real bees' Table S1, parsed (`real_bees.py`): seven bees, 22 to 37 bouts each in the pentagon. I have looked at the
  sequences and reckoned by hand that an exact shortest round (12345 or 54321 and nothing else) first comes at bouts 19, 23, 15,
  28, 22, 19 and 16: the middle bee at 19. So nothing about the REAL bees is on this sheet.
- Of the MODEL I have run only the ruler (`made_up.py`: one flower, two flowers, made-up runs for the scorer's lines; 14 cases as
  expected, one fault of the scorer found and mended), with one slip: a first run of the page's test let the page's model bees
  number 1 and 2 fly the pentagon, to hold the page against its own core. The test printed nothing of their trips and I have not
  looked at them; that part of the test is not run again before the seal. No other model bee has flown the pentagon. My reckoning beforehand: with the
  second paper's start a bee leaves flower 1 for the nest about 22 times in 100, so most early trips end before every flower is
  visited; a shortest round by chance is about 1 trip in 200.
- Where the papers are silent the choices are mine and stand in the head of `sim.py`: the flight home is part of a route and is
  strengthened with it; the first trip on every flower counts as the shortest so far; a flight used twice is strengthened once.
  The first paper's start ("the nearest flower" with 0.6) does not say which of two equally near flowers is meant; the lines
  below use the second paper's start, which needs no such choice.

## The run (the scorer's own words are in `score.py`)

1,000 model bees (numbers 1 to 1,000), 40 trips each, in the pentagon (50 m sides; the nest 55.9 m from flowers 1 and 5, which
makes the shortest round the paper's 311.8 m); the start of 2013 (inverse squared distance); factor 2; the rule "no longer than the
shortest so far". A SHORTEST ROUND is a trip on every flower with the length 311.8 m: nest, 1, 2, 3, 4, 5, nest, or the other way.

## The lines (odds that the line HOLDS)

1. At least half of the bees fly a shortest round at least once in their 40 trips. 0.45
2. Among those bees, the middle one first flies it between trip 11 and trip 27 (the real bees' middle is 19; give or take 8).
   0.45 (NO VERDICT with fewer than 100 such bees)
3. Of the last ten trips of all bees, at least half are shortest rounds. 0.25
4. The mean length of the trips on every flower falls by a third or more from the first five trips to the last five. 0.85
5. Landings on a flower already visited in the trip are fewer, a trip, in the last five trips than in the first five. 0.90
6. Of the first five trips, at least 30 in 100 end at the nest before every flower is visited. 0.85
7. Among bees whose last five trips are one and the same shortest round, each way round has at least 40 in 100. 0.80
   (NO VERDICT with fewer than 50 such bees)
8. At least 20 in 100 bees end with five trips that are one and the same round on every flower and NOT a shortest one. 0.35

Eight lines, about three facts (does the model as I read it find the shortest round in a day's trips; does it learn at all; does
it get stuck). Flat forecasts beside mine: one half, and the mean of my odds.

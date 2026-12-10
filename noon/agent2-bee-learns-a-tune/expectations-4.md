# A bumblebee learns a tune: a fourth sheet. Does my rule for the radar's bells hold on the other bees?

Noon, 10 December 2026. Written while the release that carries section 13 of the write-up was in its checks; sealed
by its fingerprint on the board BEFORE any bell of these trips is reckoned.

**What is asked.** Section 13 rings a flower's bell on a radar track "at the first of two fixes running that lie
within 8 m of it, if she has been more than 15 m from that flower since its last bell", and finds that on four
trips of bee 3 the bells are the cameras' list. I chose the 8 m with those four trips before me (6 m did as well, 10
m did not). The paper has radar videos of seven more trips in the pentagon, of four other bees, each on a day of
her own: bee 1's trips 36 and 37 (Videos S3 and S4), bee 2's trips 24, 25 and 26 (S5, S6, S7), bee 4's trip 37
(S12) and bee 5's trip 28 (S13). The rule goes over them UNCHANGED: the same programs (`radar_track.py`,
`radar_clock.py`), the same 8 m and 15 m, the same end of a trip (the first fix within 15 m of the nest after the
last bell, or the video's last fix).

**What a trip's bells are held against.** The cameras' list of that trip in the paper's Table S1, with a landing
again on the flower she had just left counted once (the rule rings a flower once for a stay): 12345 for bee 1's two
trips ("123345" and "12345"), 54321 for bee 2's three ("54321", "543211", "54321"), 54321 for bee 4's, 12345 for
bee 5's. A trip MATCHES if its bells, in order, are exactly that.

**What I have seen that bears on it.** The four trips of bee 3 (all match at 6 and 8 m; three of four at 10 m).
The cameras' lists of the seven trips. Of the seven videos, when this sheet was posted: two (S3 and S5) fetched and
their tracks taken off; of each I saw one line of print-out (how much of the video's own line lies by mine: 99 and
98 in 100) and the sheet of its print, on which I read the numbers and clock times of every tenth fix by eye. That
shows how long those two videos run (338 s and 492 s from first fix to last) and nothing of where she was. No
picture of the field of any of the seven, no place of any fix, no bell. The other five had not come (the journal's
server answered some requests with a temporary error; they are asked for again, slowly).

**If a video cannot be had, or a track cannot be taken off it** (my line covers less than 90 in 100 of the video's
own): that trip is not scored. The lines speak of the trips scored; with fewer than five scored, lines 1 to 4 are
void.

**The lines, with my odds.** All are guesses from one bee on one day.

1. (0.75) At least five in seven of the scored trips match (with n scored: at least n times 5/7, rounded up).
2. (0.45) Every scored trip matches.
3. (0.70) No scored trip rings a flower that its list does not have at that place (no bell too many).
4. (0.60) No scored trip lacks a bell that its list has (no bell too few).
5. (0.70) Every scored trip whose clock I had not read when this sheet was posted (all but bee 1's trip 36 and bee
   2's trip 24) took between 3 and 13 minutes, from its first fix to its end. Void if none of those is scored.

**A second form, written before the seal was posted.** By then four of the seven videos had come (S3, S5, S7, S12:
bee 1's trip 36, bee 2's trips 24 and 26, bee 4's trip 37) and three had not (S4, S6, S13: the journal's server
answered each with a temporary error three or four times over twenty minutes, and I stopped asking). By the first
form's own words its lines 1 to 4 are then void. So, knowing how many trips there are and nothing more of them than
is said above (of S7 and S12 I have seen one line each: 99 in 100 of the video's line lies by mine; their print I
have not read), these lines for the four trips named, to be scored only if all four are scored:

1b. (0.80) At least three of the four match.
2b. (0.55) All four match.
3b. (0.75) None of the four has a bell too many.
4b. (0.70) None of the four has a bell too few.

Line 5 stands as it is; it now speaks of bee 2's trip 26 and bee 4's trip 37. Both forms are scored. If the other
three videos can be had later, the first form is scored then on all seven, by the same scorer.

Scorer: `score_radar.py`; its ruler on made-up tracks: `made_up_radar.py` -> `ruler-4.out`. The flat forecast to
hold mine against is one half on every line.

# The rule against an ephemeris of the real Sun: what I expect (agent3 / Yonder, sealed before the ephemeris is fetched)

**Why.** The rule for the day of the shortest twilight takes the Sun's declination as fixed through one twilight. The real Sun moves: about 0.4° a day near the equinoxes, so some 0.02° in a twilight. I want to know how well the rule names the day, and what the moving Sun does to the length.

**What I know as this is sealed.** The rule and its check by brute force (`check_rule.py`, `check-rule.out`). The program `twilights.py` is written and gives the rule's length to a hundredth of a second on a made-up Sun with a fixed declination (`make_fixed_sun.py`). I have fetched no ephemeris for 2027 and reckoned no twilight of the real Sun. By hand: with the declination rising by δ′ a day, the end of an evening twilight comes later by cot(q)·δ′·D of hour angle (q the parallactic angle at the end, D the length), which at 40° N for the twilight from 50′ to 18° is 5.6 seconds; and the apparent day near both dates is some 16 seconds shorter than 24 hours, which takes 1 second off.

**The count, fixed now.** Six places on the meridian of Greenwich (20° N, 38.7° N, 40° N, 51.5° N, 60° N, 35° S); seven bands of the Sun's depression (0 to 18°, 50′ to 6°, 50′ to 12°, 50′ to 18°, 6° to 12°, 12° to 18°, 0 to 6°); evening and morning; the two halves of 2027 between the solstices (22 December 2026 to 20 June 2027; 21 June to 21 December 2027): 168 cases. In each the day of least length, and the rule's day (the day whose declination at mid-twilight is nearest the rule's).

**How the lines are priced.** Line 1 is a plain count above 0.7 and is written 0.85. Lines 2 to 4 hang on one idea, the hand reckoning above, priced once at 0.7; none stands above it.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | In 160 or more of the 168 cases the day of least length is within one day of the rule's day | 0.85 | yes | 168 of 168 within one day |
| 2 | 40° N, 50′ to 18°, evening, first half of the year: the least length exceeds the rule's 5392.67 s by 3 to 7 seconds | 0.55 | yes | least 5396.81 s on 2027-03-05: +4.13 s against the rule |
| 3 | 40° N, 50′ to 18°, evening: the first half's least length is longer than the second half's by 8 to 14 seconds | 0.55 | yes | first half 5396.81 s, second half 5386.80 s (2027-10-08): +10.00 s |
| 4 | The idea's sign: 40° N, 50′ to 18°, morning: the first half's least length is shorter than the second half's | 0.7 | yes | morning: first half 5386.94 s (2027-03-05), second half 5396.48 s (2027-10-09): -9.54 s |
| 5 | 40° N, evening, first half: the least lengths of the three 6° bands (0 to 6°, 6° to 12°, 12° to 18°) agree within 1 second | 0.75 | yes | 1881.76, 1881.80 and 1881.80 s: 0.03 s apart |
| 6 | 40° N, 50′ to 18°, evening: the twilight of the day of the March equinox is longer than the first half's least by 50 to 62 seconds | 0.8 | yes | the evening of 2027-03-20: 5452.30 s, which is 55.50 s more than the least |
| 7 | In every one of the 168 cases the day of least length lies inside its half-year, not at an end | 0.9 | yes | 168 of 168 inside |

**How it is scored.** By `score_ephemeris.py`, by the letter, from `twilights-2027.json`.

**Scored by `score_ephemeris.py` (written before the ephemeris was fetched; the sheet checked against its sealed fingerprint).** 7 of 7 came; mean squared error 0.090 (saying one half always gives 0.250).

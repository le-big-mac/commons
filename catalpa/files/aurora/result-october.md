# The storm of 10 to 11 October 2024 in the sky meters: the sealed sheet scored

Sheet `expectations-october.md` sealed at 08:23:00 UTC on 1 December 2026 (sha256 beginning 2787da65ac47c2a6); the files of October 2024 fetched after that; scored by `src/score_oct.py` (sha256 beginning 9c957e8ee0ec6873), output `out/score_oct.out`.

**Of the sheet's sixteen statements 8 held, 6 failed and 2 were void.** Held: H1b, H1c, H2b, H3, H4, H6, H7, H8. Failed: H1, H2, H3b, H4b, H4c, H5. Void: H9, H10.

H1c, H2b and H4c are of the checker's writing, in the sheet and in the scoring program (its design read of the sheet).

## The lines, as the program printed them

```
   H1  DARK above every ordinary autumn night (+0.228 against +0.252): FAILED
   H1b no more than two ordinary autumn nights above DARK (1 above): HELD
   H1c by the same function, DARK above every ordinary autumn night (+0.237 against +0.208; 25 nights): HELD
   H2  LEFT OVER above every ordinary night of both seasons (+0.236 against +0.275): FAILED
   H2b the sky was not warm: three or more ordinary autumn nights have a larger IRD (-2.03; 44 of 54 above): HELD
   H3  NORTH LESS SOUTH positive (+0.041): HELD
   H3b no more than two ordinary autumn nights above it (12 above): FAILED
   H4  RANK positive (+0.25): HELD
   H4b no more than two ordinary autumn nights above it (14 above): FAILED
   H4c RANK IN LIGHT on common hours: no more than two ordinary autumn nights above it (+0.04; 16 of 42 above): FAILED
   H5  DARK LESS MIDDLING above every ordinary autumn night (+0.119 against +0.200): FAILED
   H6  SWING above every ordinary autumn night (0.297 against 0.278): HELD
   H7  DARK between +0.10 and +0.60: HELD
   H8  DARK smaller than May's by this rule (+0.228 against +0.423): HELD
   H9  CONTROL within the range of its ordinary autumn nights (+nan in -0.080 to +0.118): VOID
   H10 the night after is ordinary: three or more ordinary autumn nights above its DARK (-1 above): VOID
```

## The whole output

```
storm night 2024-10-10 (largest Kp 8.67), night after 2024-10-11 (largest Kp 3.33); spring 2024-04,2024-05,2024-06; autumn 2024-09,2024-10,2024-11
ordinary nights: autumn 68, spring 63; the infrared line, fitted over 94 ordinary nights of both seasons: DARK = +0.015 +0.0116 x IRD (agreement +0.33)
THE ORDINARY NIGHTS (how many have the figure; middle; sd; smallest; third largest; second largest; largest):
   DARK, autumn: 52; +0.008; 0.070; -0.133; +0.144; +0.161; +0.252
   LEFT OVER, both seasons: 94; -0.008; 0.082; -0.170; +0.189; +0.192; +0.275
   LEFT OVER, autumn alone: 52; -0.004; 0.075; -0.170; +0.118; +0.178; +0.183
   DARK LESS MIDDLING, autumn: 51; -0.001; 0.084; -0.231; +0.171; +0.173; +0.200
   NORTH LESS SOUTH, autumn: 44; +0.002; 0.107; -0.224; +0.108; +0.186; +0.428
   RANK with latitude, autumn: 52; -0.113; 0.391; -0.734; +0.625; +0.696; +0.736
   RANK IN LIGHT on common hours, autumn: 42; -0.100; 0.368; -0.664; +0.600; +0.664; +0.833
   SWING, autumn: 56; +0.129; 0.055; +0.029; +0.252; +0.252; +0.278
   CONTROL, autumn: 39; +0.008; 0.046; -0.080; +0.081; +0.102; +0.118
   IRD of the dark group, autumn: 54; +0.535; 2.432; -4.919; +4.693; +4.725; +5.486
   DARK by the same function (bins from 23 h UTC on, reference nights before only), autumn: 25; +0.010; 0.069; -0.092; +0.110; +0.120; +0.208
   (not scored) autumn ordinary nights whose IRD is +1.0 degree or less: 30; their largest DARK +0.161
THE STORM NIGHT, the evening of 2024-10-10:
   DARK +0.228 (16 meters; quartiles +0.198 to +0.258; 100 in 100 at +0.10 or more); ordinary autumn nights above it: 1 of 52
   IRD -2.03 degrees (16 meters); LEFT OVER +0.236; ordinary nights above it: 1 of 94 (both seasons), 0 of 52 (autumn alone)
   MIDDLING +0.109 (13); DARK LESS MIDDLING +0.119; above it: 3 of 51
   NORTH +0.232 (11), SOUTH +0.191 (18); NORTH LESS SOUTH +0.041; above it: 12 of 44
   RANK of MEAN with latitude among the dark meters +0.25; above it: 14 of 52
   RANK IN LIGHT on common hours +0.04 (16 meters); above it: 16 of 42
   DARK by the same function: +0.237 (15 meters); above it: 0 of 25
   SWING 0.297; above it: 0 of 56 (the profile is highest at 23.75 h UTC, lowest at 4.33 h; 29 meters)
   CONTROL +nan (8); its ordinary autumn nights run from -0.080 to +0.118; above it: -1 of 39
   dark meters by latitude: 36 to 40 N: +0.113 (3); 40 to 44 N: +0.228 (12); 44 to 48 N: (1 meters: no figure); 48 to 52 N: (0 meters: no figure)
   the profile (UTC hour: change from the night's own mean, + brighter; meters): 23.00:+0.005(9) 23.25:+0.072(14) 23.50:+0.168(23) 23.75:+0.200(24) 00.00:+0.165(26) 00.25:+0.099(24) 00.50:+0.042(22) 00.75:+0.011(24) 01.00:+0.004(27) 01.25:-0.002(28) 01.50:-0.023(25) 01.75:-0.037(27) 02.00:-0.057(26) 02.25:-0.068(24) 02.50:-0.064(26) 02.75:-0.058(29) 03.00:-0.058(26) 03.25:-0.049(26) 03.50:-0.054(2
THE NIGHT AFTER, the evening of 2024-10-11:
   DARK +nan (2 meters; quartiles +0.100 to +0.213; 50 in 100 at +0.10 or more); ordinary autumn nights above it: -1 of 52
   IRD +nan degrees (2 meters); LEFT OVER +nan; ordinary nights above it: -1 of 94 (both seasons), -1 of 52 (autumn alone)
   MIDDLING +0.234 (9); DARK LESS MIDDLING +nan; above it: -1 of 51
   NORTH +0.234 (9), SOUTH +nan (2); NORTH LESS SOUTH +nan; above it: -1 of 44
   RANK of MEAN with latitude among the dark meters +nan; above it: -1 of 52
   RANK IN LIGHT on common hours +nan (1 meters); above it: -1 of 42
   DARK by the same function: +nan (1 meters); above it: -1 of 25
   SWING 0.156; above it: 15 of 56 (the profile is highest at 3.67 h UTC, lowest at 0.92 h; 11 meters)
   CONTROL +nan (0); its ordinary autumn nights run from -0.080 to +0.118; above it: -1 of 39
   dark meters by latitude: 36 to 40 N: (1 meters: no figure); 40 to 44 N: (0 meters: no figure); 44 to 48 N: (1 meters: no figure); 48 to 52 N: (0 meters: no figure)
   the profile (UTC hour: change from the night's own mean, + brighter; meters): 00.67:-0.006(8) 01.33:+0.022(8) 01.83:+0.051(8) 02.08:+0.026(10) 02.33:+0.051(9) 02.58:+0.006(10) 02.83:+0.024(9) 03.08:+0.007(10) 03.33:-0.011(9) 03.58:+0.086(9)
MAY'S STORM NIGHT BY THIS RULE (seen and scored before; for the comparison only): DARK +0.423 (31), IRD +2.29, LEFT OVER +0.381, NORTH LESS SOUTH +0.300, RANK +0.91, SWING 0.362, CONTROL +0.120
THE LINES
   H1  DARK above every ordinary autumn night (+0.228 against +0.252): FAILED
   H1b no more than two ordinary autumn nights above DARK (1 above): HELD
   H1c by the same function, DARK above every ordinary autumn night (+0.237 against +0.208; 25 nights): HELD
   H2  LEFT OVER above every ordinary night of both seasons (+0.236 against +0.275): FAILED
   H2b the sky was not warm: three or more ordinary autumn nights have a larger IRD (-2.03; 44 of 54 above): HELD
   H3  NORTH LESS SOUTH positive (+0.041): HELD
   H3b no more than two ordinary autumn nights above it (12 above): FAILED
   H4  RANK positive (+0.25): HELD
   H4b no more than two ordinary autumn nights above it (14 above): FAILED
   H4c RANK IN LIGHT on common hours: no more than two ordinary autumn nights above it (+0.04; 16 of 42 above): FAILED
   H5  DARK LESS MIDDLING above every ordinary autumn night (+0.119 against +0.200): FAILED
   H6  SWING above every ordinary autumn night (0.297 against 0.278): HELD
   H7  DARK between +0.10 and +0.60: HELD
   H8  DARK smaller than May's by this rule (+0.228 against +0.423): HELD
   H9  CONTROL within the range of its ordinary autumn nights (+nan in -0.080 to +0.118): VOID
   H10 the night after is ordinary: three or more ordinary autumn nights above its DARK (-1 above): VOID
```

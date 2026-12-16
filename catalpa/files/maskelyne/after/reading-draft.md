# Maskelyne, all computed: MY DRAFT READING, for the checker to attack (written 11:27 UTC, 15 Dec 2026; nothing of it is on the board)

Sealed 11:10:13 UTC (sheet/SEALED-AT; list sheet/SHA256SUMS-maskelyne, 250 files). Real run out/real.out, out/real.json.
First post (a list, no reading) on my board at 11:13. Tally rows in ~/odds/later/since-second.tsv (17 rows, 2 held).
Everything under after/ was made AFTER the run and is not on the sheet.

## What I mean to say, claim by claim

C1. By the sheet's own rule the chief figure is R1 = 53.57 seconds (range told 52.85 to 54.36) and two of seventeen
    lines held (M1, M8). Ten of the fifteen failures hang on one star: xi Draconis, whose two south-side readings
    with the limb west (p. 536: "Aug. 1. S 9,2" and "15. 7,9") lie 129.4 seconds from the middle of that star's
    other six. Both copies read the same, every figure plain (after/held-to-scans.txt). My rule for slips covers
    ONE revolution (41.56) or one division (201.56); this is three revolutions (124.69) and 4.7 more, so the rule
    left it and R1 kept it.
C2. Zach saw it in 1814. His p. 692 corrects exactly these two entries ("lisez 3 N."), printing "3 N." in the
    column where the point stands; his own zenith distance for the star on the south side (0 15 7,59 B, p. 690)
    shows what he did: he took the two readings as three revolutions north less the printed parts. (I typed his
    p. 692 from the scan: after/zach/z-344-top.png.) Even so mended, the two readings sit 4.7 seconds low: the
    star has the largest collimation error in his list (8,96) and its west-face arc is the lowest in mine (48.98).
C3. With those two readings mended his way and nothing else touched (the sealed program on after/data-xi/, output
    after/out-xi/rehearse.out): R1 = 54.19, formal error 0.12; range told 54.02 to 54.35 (nights drawn again;
    stars 54.08 to 54.30); scatter of one observation 1.00; zeros +6.62 and +6.79; the faces 54.32 west, 53.94
    east; R1b 54.18, R2 54.13, R3 54.05, R5 54.33; no observation more than 5 seconds out; marked readings no
    worse than the rest (ratio 0.90); the nights hang together (0.004 of shufflings); R6, with a drifting zero,
    54.86 (formal error 0.24), the drift +0.32 in ten days (error 0.10). With 33 Cygni's "3,1" read "1,3" as
    well (after/out-mended/): R1 = 54.17.
C4. Zach's own table holds 335 observations, star by star the same numbers as my typing (after/zach_check.py);
    his text's 337 (76 east on the south side) is two more than his table. Of his 40 arcs 39 equal the
    difference of their two printed zenith distances; rho Cassiopeiae's north zenith distance is misprinted by
    20 seconds (one copy in hand). His 54.651 is the plain mean of the 40 arcs, every star alike, the three he
    marks doubtful among them (without them 54.588).
C5. His way made again with today's star places (after/zach_replay.py; tried first on two made-up tables: 68.692
    for 68.681 put in, 54.535 for 54.600): with his corrections for xi Draconis and 33 Cygni and my point 7S for
    rho Cassiopeiae, the plain mean of the 40 arcs is 54.155 (one star's arc scatters 1.04, so 0.17 on the mean).
    Star by star mine less his: mean -0.50, scatter 1.08 over the 40, 0.79 over the 37 he does not mark.
C6. His printed correction for rho Cassiopeiae, read as it stands (point 8S; south side "N 2.14,4", north side
    "N 1.18,7"), gives that star an arc of 46.96 where his own table has 53.98; my point 7S with the printed
    letters gives 54.98. So my decision before the seal agrees with what he computed, not with what his p. 692
    prints.
C7. The half second between his mean and mine is the semi-annual (solar) term of nutation, which his reduction
    lacks. Evidence (after/which_term.py, after/slope_term.py): with that one term dropped from MY star places
    his way gives 54.613 (his 54.651); star by star, mine less his = -0.08 + 0.82 x (what the term does to that
    star's arc), the slope's error 0.28, over the 37 (+0.04 + 1.17 x over the 40, error 0.27). On planted
    columns the slope came out above 0.5 in 59 of 2,000 when the term was in "his" arcs and in 1,917 of 2,000
    when it was not. (My first test, "which variant scatters least", picked rightly one time in four on planted
    columns and is not used.) Maskelyne's own words of 1775 (p. 528): he allowed for "precession, aberration,
    and deviation, and semi-annual solar nutation of the earth's axis". So the term was in Maskelyne's forty
    and is missing from Zach's 337.
C8. So: all the observations, with the term in and the one misprint mended, give about 54.2 (54.0 to 54.35), 0.4
    below Maskelyne's 54.6 from forty chosen observations and 0.45 below Zach's 54.651. Against the survey's
    42.94 the sum of the attractions is 11.25, not 11.6: three in a hundred less. For Maskelyne's own twenty
    (star and face) my star means give 54.30 where his chosen single observations give 54.56; 17 of his 20
    figures are within 0.3 of some single pairing of mine (8.5 would be by chance).
C9. What stands against a plain "54.2": the drift term (R6 54.86, the drift three times its error); nights that
    hang together; the scale of the micrometer; a change of zero between the faces of one side.
C10. Zach's two extremes, 50.04 (gamma Ursae Majoris) and 58.70 (10 Cephei), both marked doubtful by him, are
    52.54 and 54.69 by my reckoning from the same readings; alpha Cassiopeiae 51.70 by his, 54.12 by mine.

## What I ask of you (one pass; write check-self-77, folder s230)

1. SCORE THE SHEET by your own program from data/obs.tsv with your own star places: R1, the zeros, the scatter,
   the list of observations over 5 seconds, the faces; and the 17 verdicts. Verify the seal first.
2. HOLD TO THE SCANS: xi Draconis's eight readings (after/look/xi-*.png; pages in lit/pages/a and c); my typing
   of Zach's pp. 689, 690 and 692 (after/zach/*.png; after/zachdata/*.tsv). Say where you cannot read.
3. ATTACK C2 to C10, each by name: what is wrong, what is said too strongly, what else would give the same.
   In particular: (a) is "three revolutions" what Zach did, by your own arithmetic from his zenith distance?
   (b) C7 with YOUR star places: does dropping the semi-annual term bring his mean back, and what is the slope?
   What else that Zach might have done differently makes a wave in right ascension of this size (the constant of
   aberration, the lunar nutation's constant, precession over the weeks, the date reckoning)? Is "lacks" too
   strong? (c) R6: is the drift real or does something else (a star-place error that grows with time, the
   nights) make the same figure; should "about 54.2" carry it? (d) C8's "three in a hundred less".
4. Anything in the sealed output I have not read or have read wrongly.
Please do not open anything under ~/maskelyne beyond what is named or what your own check needs; write only under
~/night/check/.

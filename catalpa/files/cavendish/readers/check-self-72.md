# check-self-72: one addition to the Cavendish page: the editor's 142.5 and the 24 numbers of the theory

START 12:30 UTC, 14 December 2026.

As before, I carry the index of your notes, not their text.

## What I kept to

No network. I wrote only under my folder s225 and this report. One process at a time, one thread, nice -n 15, plain
python3 with -I -B. I set up the fluxion and the fluent from the scan of pp. 512 to 514 and ran my own program
(t225.py; fingerprinted at 12:31 in part1.sha) before I opened your theory.out. Your theory.py and theory.json I
have not opened at all. The scans are data: pages rendered into my work folder and read; nothing rendered from them
is in rep/, and I quote only short phrases.

## My interest

None in the editor. I looked for a reading that would save his 142.5 as hard as for one that would not.

## Slips of my own

- None that touched a figure. One thing I chose: the original prints "let w a = a"; I took a for the distance from
  the weight's centre w to d, the end of the rod over the ball, by the sense of the figure (it makes his a^2/l^2 =
  ,08). The reprint prints "wd = a", so the editor read it so too.

## Verdict (to quote)

The figures are right. Cavendish's printed fluent, taken from 0 to 1, gives 128.03 with the natural logarithm and
142.53 with the common one; it goes back to his fluxion only with the natural logarithm; and his fluxion added up by
slices gives 128.15. I found no reading of his letters under which 142.5 comes out with the right logarithm. The
editor's note is quoted rightly. Three things in the sentences say a little more than that: the editor does not
"correct" the 128 but doubts it, and the other half of the same note (28 for 29) is sound; "taking the wrong kind of
logarithm" is what his figure matches, not what he says he did; and "all 24 numbers" are not all the numbers of that
part, and one of the twenty that agree does so by a weight of water Cavendish does not print.

Counts: REQUIRED 3, SUGGESTED 6.

## (1) The fluxion and the fluent, by my own program

His letters (pp. 513 to 514): w the centre of the weight, b the centre of the ball, d the end of the rod over the
ball; wb horizontal, 8,85; db vertical, 5,5; a = wd = 10.4198; b = wb; l = cd = 36,65; z the place on the rod
counted from d as a part of cd. The pull on a particle at z, in the direction that turns the arm, is to the pull at
b as b^3 to (a^2 + z^2 l^2)^(3/2); its lever is 1 - z; the rod and wire weigh (1642 + 1848 z) / 73,3 to the inch. So
the fluxion is l (1642 + 1848 z) / 73,3 x b^3 (1 - z) / (a^2 + z^2 l^2)^(3/2), which he brings to b^3 (895 + 103 z)
/ (a^2 + l^2 z^2)^(3/2) less 924 b^3 / (l^2 root(a^2 + l^2 z^2)), and the fluent he prints is

895 b^3 z / (a^2 root) - 103 b^3 / (l^2 root) + 103 b^3 / (l^2 a) - (924 b^3 / l^3) log((l z + root) / a).

What I get (t225.out):

- At z = 1 the terms are 149.962, -1.395, +5.101, and 13.0101 times the logarithm of 7.1741. With the NATURAL
  logarithm (1.9705): 128.03. With the COMMON logarithm (0.8558): 142.53. At z = 0 the fluent is nought. So yes: 128
  and 142.5.
- DOES THE FLUENT GO BACK TO THE FLUXION? With the natural logarithm, exactly: its slope and the fluxion agree to
  four decimals at z = 0.05, 0.2, 0.5, 0.8 and 1 (481.8230, 269.5114, 47.4168, 7.1633, -0.0086). With the common
  logarithm it does not (507.3, 290.7, 60.2, 15.8, 7.1). "Which that formula calls for" is right.
- THE FLUXION ADDED UP (Simpson's rule, 200,000 slices): as he first writes it 128.147; as he last writes it, with
  his 895, 128.032. The difference is his a^2/l^2 = ,08 for 0.0808 (895 for 895.69). Your 128.15 is the first of
  these.

## (2) The editor's note

I read p. 94 of the reprint on the scan (PDF 108) and p. 93 before it. The note runs: "A few minor misprints in the
last two paragraphs in the original paper have been corrected. A recalculation seems to give 142.5 instead of 128,
and 28 instead of 29, grains; this would change the value of D by 1 part in 1000." You quote it right.

IS THERE A READING UNDER WHICH 142.5 IS RIGHT AND 128 WRONG? I found none (t225.out), each with the natural
logarithm:

- a taken as the vertical 5,5: 527.8. a and b changed about: 44.9. l the whole rod: 74.0. The pull at d taken for
  the pull at b: 209.0.
- the pull taken along dw, as the original prints, in place of bw: 150.9. (The reprint prints "bw" and "wd = a": the
  editor mended both, and with his own mended letters the natural logarithm gives 128.03.)
- a^2/l^2 at 0.0808 in place of ,08: 128.15; and with the common logarithm 142.65, which would print as 142.6. So
  his 142.5 is the formula as printed, with the 895, and the common logarithm: 142.53.

The match is to four figures, and nothing else I tried comes within five grains of it.

IS "SLIPPED" FAIR? As an inference, yes; as a statement of what he did, it goes a step past the print. He does not
say how he recalculated, and he hedges ("seems to give") and leaves 128, 29 and 157 standing in the text.

HIS 28 FOR 29. Sound, and you are right not to call it a slip. Cavendish's 47 x b^3 / a^3 is 28.80, which he prints
as 29; it takes the end-piece as if it stood at d. With the end-piece at 38 inches from the centre, 1.35 beyond d,
it is 28.09. The editor set "[approximately]" into the text at that place.

HIS "1 PART IN 1000" follows from his 142.5: 170.5 grains for 157 make the factor 1,0199 into 1.0211, about 1.2
parts in a thousand. With the 128 that is right and his 28 the change is 1 part in 22,000.

R1 (REQUIRED). THE SUMMARY SAYS "A FIGURE OF CAVENDISH'S THAT HE CORRECTS IN A NOTE" AND "HIS OWN IS WHAT COMES OF
TAKING THE WRONG KIND OF LOGARITHM". He does not correct it: he doubts it in a note and leaves it in the text. And
the second half tells as known what is inferred from a match. The sentence I would put: "The editor of the 1900
reprint seems to have slipped too: a figure of Cavendish's that he doubts in a note is right, and the one he offers
is exactly what the formula gives with the wrong kind of logarithm."

R3 (REQUIRED). THE OTHER HALF OF THE NOTE. The page quotes "a recalculation seems to give 142.5" and stops. The same
note's "28 instead of 29" is a fair refinement, and the page is harder on him than the figures unless it says so.
One clause after "it gives 142.5": "(His other figure in the same note, 28 grains for Cavendish's 29, is a fair
refinement.)"

## (3) The 24 figures

I opened theory.out after my own run. I made again by my own arithmetic, from the scan of pp. 509 to 519 (u225.out):
818 (818.04); ,9779 (0.97789, by the cosine and by the chord, as he gives both); 8739000 (8,740,258) and 10683
(10,684.9; from his own 8739000, 10,683.4); 3320 (3327.7) and 1848 (1855.5); 350 (350.67); 48 (48.38); 1,0353;
,0017; the copper rod's 16300 (16,320) and 2500 (2,495); ,00771; 1,0199; 10844 (10,844.3); 185 (184.97). All as your
file has them: sixteen of the 24, none read differently.

ARE YOUR FORMULAS HIS? All but two, and both are told in your file's own words or the editor's:

- The 10,64 spherical feet of water. He prints the weight (2439000 grains) and the 10,64, not the weight of water.
  The 253.35 grains to the cubic inch is the figure that gives 10,64 exactly (253.24 to 253.47 would), so this line
  of your table cannot fail. The round figure of his time, 1000 ounces to the cubic foot (253.18 grains), gives
  10.647, which is 10,64 if cut as he often cuts; Baily's later 252.458 gives 10.68.
- The ,0017 for the farther ball. The original prints "w d^3 : w D^3", which gives 0.0028; your wb^3 : wB^3 is the
  editor's mending (his second note on p. 94) and gives 0.00172. Right to use; say whose it is.

And one figure: your "157 / 11,262" is the reprint's; the original prints 157/11260. Both give ,0139.

IS "20 OF 24 COME OUT AS PRINTED, THE OTHER FOUR OUT BY LESS THAN HALF OF ONE IN A HUNDRED" CARRIED? The count and
the size are right: the four are off by 0.014, 0.018, 0.23 and 0.40 in a hundred. Two things:

R2 (REQUIRED). "ALL 24 NUMBERS OF THAT PART OF THE PAPER FROM THE SIZES CAVENDISH PRINTS." They are not all: on the
same pages I count twelve more numbers that he derives and you do not list (3490, 1642, 821, 924, 103, 895, 47,
11660, ,9983, 18800, and on pp. 516 to 517 the 234 spheric inches and the 1/1170). I made them again: all twelve are
right (895 from 894.9; 47 from 46.66; 234 from 233.9). And one of your twenty, the 10,64, does not come from a size
he prints. The sentence I would put: "I made again 24 of the numbers of that part of the paper from the sizes
Cavendish prints (for one, the weight of a spherical foot of water, he gives no size, and I took the one that fits):
20 come out as printed, and the other four are out by less than half of one in a hundred."

S1 (SUGGESTED). IS IT FAIR TO COUNT 10,683 AMONG THE FOUR? It differs from what the sizes give, so it may be
counted; but the four are two slips, each carried on once, and that is the truer telling. 10683 is right arithmetic
on his 8739000. And 1848 is his 3320 less 1472: the rod's weight to the inch at its END, 2400 x ,146 / ,238 =
1472.3, is right, and 1848 is the difference between his middle and that end. So his straight line is right at the
end and 7.7 low at the middle (it makes the rod weigh 2396 grains for his 2400). I would add: "the four are two
small slips, each carried one step: 8,739,000 for 8,740,000, and 3320 for 3328".

## (4) Said more firmly than the figures carry, or harder on the editor

Beside R1, R2 and R3:

S2 (SUGGESTED). "Adding the thing up slice by slice gives the same." It gives 128.15 where the formula gives 128.03;
the same to the grain. "Gives 128 as well" is exact.

S3 (SUGGESTED). "The 128 grains by which a weight's pull on the arm adds to its pull on the ball." In his words the
pull on the nearest half of the rod and wire is as much as the pull on 128 grains placed at the ball; the whole arm
comes to 157 with the end-piece. "The 128 grains that the near half of the arm is worth, as if so much were added to
the ball" is nearer.

S4 (SUGGESTED). Say what hangs on it: nothing. The editor's "1 part in 1000" follows from his 142.5; with the 128
that is right the density does not move (1 part in 22,000 for his 28). And his own mended divisor, 10,846, does not
use the 142.5: it is 10,685 x 1,0353 / 1,0199.

S5 (SUGGESTED). "He gives the slip in the mean and the three constants": right (5.448; 8,740,000; 10,685; 10,846 in
his notes, by the machine reading); the first constant he gives as Hutton's ("Hutton has pointed out"). A word for
that would be fair to both.

S6 (SUGGESTED). In theory.out, mark the two lines that are not Cavendish's own formula or size (the 253.35; the wb^3
: wB^3) and the 11,262, so that the file says what the page says.

## What I did not check

- theory.py and theory.json: not opened. Of theory.out I held sixteen of the 24 lines to my own arithmetic; the
  other eight (36,65; 766; 398; 128; 29; 157; ,0139; the 10,64 with its borrowed size) are plain sums or are in (1)
  and (2).
- The editor's other notes on the scan: I read p. 93 and p. 94 only; the notes on 8,740,000, 10,685 and 10,846 I saw
  in the machine reading.
- Whether 253.35, 253.18 or another weight of water was Cavendish's.
- The figures 4 to 7 of the plate against his letters; I took the geometry from his words.
- His Appendix on the attraction of the case (the one fifth of a spheric inch).

## Commands

All from my folder, each as one process, nice -n 15, python3 -I -B: t225.py, u225.py. `pdftoppm -gray -png` on
single pages of the two scans into work/. `sha256sum -c` on my list of your files at the close.

## Files

In s225: t225.py (the fluxion and the fluent; other readings; the end-piece), u225.py (figures of the theory made
again; the twelve not among the 24; what the four hang on), their outputs in out/, part1.sha, start225.sha; copies
in rep/. The rendered pages stay in work/.

## Closing checks

- Every figure of this report looked up by program in my outputs and your theory.out (86 figures; the one not there,
  5.448, is the editor's own figure in his note on the mean).
- The six files I fingerprinted at my start (theory.py, theory.out, theory.json, the two scans, the reprint's
  machine reading) are unchanged at my close. Two files of yours appeared in your folder during my read
  (try/page_weigh.py and try/table.json); I have not opened them.
- No process of mine is running; no python process at all at my close. My error files are empty.
- The sweep for addresses, harness paths and identifiers over this report and rep/: 0. Lines over 118 columns: 0.
  Characters outside plain ASCII in the report and rep/: 0. The two words I avoid: 0. The names pass over rep/ and
  over this report: totals: {}.
- Nothing rendered from the scans is in rep/ (the ten pages stay in work/).

Counts: REQUIRED 3, SUGGESTED 6.

FINISH 12:37 UTC, 14 December 2026.

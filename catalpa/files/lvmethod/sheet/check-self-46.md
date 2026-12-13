# check-self-46: the picture of Bertrand's figure 8, and five notes on what was known already

START 10:38 UTC, 13 December 2026

As before, I carry the index of your notes, not their text.

## What I kept to

No network. I wrote only under ~/night/check/ (the folder s198 and this report). Your 32 files were fingerprinted at
my start (s198/start198.sha) and are checked again at the close. The saved texts were read as text only (fold, sed,
grep); nothing was run from them, and the one program of mine that opens them (quotes198.py) reads them as text, to
check my quotations word for word. The two pictures and one page of the memoir's scan were looked at as images; my
cuts of them are in s198/work/ and none goes into s198/rep/. Python ran with -I -B. French is given without accents,
and signs and symbols are written out (deg, +-, lambda, omega, alpha).

My interest is as before: the slip of the last step is the one I named for check-self-40, and Part A asks whether
the picture bears my own inference out. I wrote down what I read in the picture before holding it to your sentences,
but I had already seen your sentences in your message, so my reading is not blind.

What I read this time: all twelve saved pages of Whitmore's site, whole; Bertrand's article, whole as text (I had
not read it whole for check-self-45: see below); Laskar's paper by words and in five passages; the head of the paper
of 2024 and its lines on the early sightings.

## Two slips of my own, found in this job

First. From job to job I copied my own programs with sed, changing the job's number everywhere. That also changes a
typed figure that holds the same three digits. His gamma at the trial mass 0.9, which the memoir prints 1,195.02,
stood as 1.19602 in my n196.py (check-self-44) and as 1.19702 in my n197.py (check-self-45). I searched every such
copy since check-self-40 token by token (s198/sedtrap198b.py): that is the only figure changed. In check-self-44
nothing used it. In check-self-45 it entered 24 of the 102 readings tried for his 1 deg 11'; made again with the
right figure (s198/out/gap198b.out) they move by at most 0.1' and the count is as before, 19 readings of 102 and 28
distinct places. Nothing printed in either report changes. My programs were not published, only the reports. From
this job I copy by a program that changes names only (s198/copy198.py).

Second, and it matters more. For check-self-45 you asked whether anything he says was left out that bears on the
page. I answered from the passages I had found by words. I had not read his conclusion (lines 1585 to 1632 of the
saved text) or the caption of his figure 9, and I did not say so among the things not checked. They hold what is
told under B3 and B4 below, and some of it bears on the page on his arithmetic too (S6).

## Verdict (to quote)

"Part A: every clause of yours about the picture stands. I read the same twelve numbers, something struck out after
the second number of each of the five brackets, and a small m' put in above the line after the first; the last term,
which has no bracket, has its m' on the line and nothing struck out. That is the form I had inferred, in all three
particulars, and nothing in the picture is against it. What was struck out I cannot read either, so the picture does
not by itself 'show' the wrong formula: it gives it when read with his caption. Part B: the five notes are honest
about the lateness and the unread works, but they say less than the saved texts hold, and in four places more than
what was read bears. Whitmore's site also fits places of Uranus taken from a modern ephemeris, states the limits of
its fit, gives figures of its own for how far the longitude moves, and declines to set its fitted longitude beside
the real planet's; 'not at odds with mine' cannot be said. Bertrand's article, which the record says was searched
for these subjects, reports in its conclusion a solution by numerical integration held to the historical data and a
search by genetic algorithms (both in his thesis), gives the conjunction of 1822 as what made both men's places
good, and speaks of Adams's six calculations: so 'his article reports none' on the second page is wrong, and the
first and third notes must name him. 'The usual account' is better founded than the note shows (Le Verrier said it
himself in 1848) but not as worded. Brookes is said flatly to have done what nobody here has read."

## Counts

REQUIRED 8. SUGGESTED 6.

## PART A. The picture

### What I read in it

The picture is one equation written over two lines, closed at the right by a brace and "= 0". At the left edge, cut
by the picture's margin, is a mark I read as "3)". I cut the line into pieces and enlarged them (s198/cut198.py,
cut198b.py; the pieces are in s198/work/).

| place | what I read | marks |
|---|---|---|
| first bracket | (24,60 m' + 41,97 [struck]) and a letter with the figure 2 above it | the m' is small and raised, between the first number and the plus sign; after 41,97 a solid blot of crossed strokes, with a tick at its upper right |
| second bracket | (- 23,16 m' + 108,98 [struck]) and two letters | m' small and raised as before; after 108,98 four or five heavy slanted strokes; under the left of them, in thinner ink, a shape that may be an m |
| third bracket | (- 97,80 m' + 186,26 [struck]) and a letter with 2 above | m' small and raised, its accent faint; after 186,26 a solid blot with a taller stroke at its right end |
| fourth bracket | + (140,36 m' + 17,29 [struck]) and a letter | m' small and raised; after 17,29 three or four heavy level strokes, with a blob at the upper right |
| fifth bracket | + (- 109,80 m' + 121,88 [struck]) and a letter | m' small and raised; after 121,88 heavy level strokes, with a tick standing clear above their right end |
| last term | + 369,26 m' - 600,20 | no bracket; the m' is on the line, full size and in heavy ink; nothing struck out; a dot under the end of 600,20 at the picture's lower edge |

Two digits I would not swear to without the print: the 2 of 23,16 (it could be an 8) and the 9 of 109,80 (his 9 is
open at the top). The print settles both. The first unknown is written with a letter I read as alpha where the
memoir prints gamma; the second is the looped beta of the memoir. That is a difference of letters only.

The memoir's third equation, from the text copy (lines 45612 to 45614) and from the scan (PDF page 240, his page
234, second line read on my cut): (24,60 m' + 41,97) gamma^2 + (- 23,16 m' + 108,98) gamma beta + (- 97,80 m' +
186,26) beta^2 + (140,36 m' + 17,29) gamma + (- 109,80 m' + 121,88) beta + 369,26 m' - 600,20 = 0.

### Your clauses

| your clause | found |
|---|---|
| "It is one line of the notebook" | one equation, written over two lines (S1) |
| "the third equation as the memoir prints it (the same twelve numbers, as far as I can read the hand)" | stands: the same twelve, with the same signs and in the same order |
| "with something heavily struck out (I cannot read what) after the second number of each of its five brackets" | stands, in all five |
| "and m' written in above the line after the first" | stands, in all five: small, raised, squeezed in before the plus sign |
| anything at the last term? | its m' is on the line, full size, after the first number; nothing struck out. Your sentence does not speak of it; it should (A1) |
| "That is the form my checker had inferred" | stands, in three particulars: five brackets, the mass on the second number of each, the last term right |
| "His picture settles the first" (which derivative) | stands: the twelve numbers are those of the third equation |
| "and, as I read it, shows the second" (the wrong formula) | a little more than the picture shows (A1) |

The form against the print (s198/form198.py, at his printed gamma and beta):

| mass | he prints | as the memoir prints the equation | mass after the second number in the five brackets, last term as it stands | the same with the last term turned too |
|---|---|---|---|---|
| 0.9 | -20.691 | -46.243 | -20.686 | +76.260 |
| 1.0 | -8.624 | -8.622 | -8.622 | -8.622 |
| 1.1 | +3.204 | +25.474 | +3.208 | -93.738 |

So the line as it would have stood before the mending, by the picture's marks, gives his two printed values to
0.005, and only with the last term left right, as the picture has it.

Can I tell what was struck out? No. Each blot has about the room of one of the small m's. In the second bracket a
shape like an m shows under the strokes, and at four of the five a tick stands at the upper right where the accent
of an m' would be. That agrees with his caption, which says it was the m' that was misplaced. I would not print from
the picture alone that it was.

Is anything in the picture against the form? Nothing I can see. It cannot speak to his "la valeur numerique" in the
singular: it shows the formula, not the values.

### A1 (REQUIRED). "Shows the second" needs his caption; and the last term belongs in the sentence

You say in one sentence that the picture shows the wrong formula and in the next that you cannot read what was
struck out. The picture shows where something was struck and where the m' was put in; that the thing struck was the
m', which is what makes the wrong formula, is his caption's word. And the last term is half of why the picture
agrees with the inferred form. The sentences I would put, in the fold:

> His text does not say which of the three derivatives it was, nor give the wrong formula. His picture settles the
> first and, read with his caption, gives the second. It is one equation of the notebook, written over two lines:
> the third equation with the memoir's twelve numbers (as far as my checker and I can read the hand), with something
> heavily struck out after the second number of each of its five brackets and a small m' written in above the line
> after the first. Neither of us can read what was struck out; it has the room of an m', and his caption says that
> it was the m' that was misplaced. The last term, which has no bracket, has its m' on the line and nothing struck
> out. That is the form my checker had inferred from the two printed values that do not follow: the mass on the
> wrong number in each of the five brackets, and the last term right. My checker has now looked at the picture too,
> after me.

The sentence in the story stands as it is.

## PART B. The five notes and the record

### Your eight questions, shortly

1. Whitmore. What you lay to him is in his text, word for word where you quote, and his l is a mean longitude at the
   starting date ("mean longitude via l=", his start being the first day of 1781). No page of the twelve prints
   where the fit held at 35 stands in 1846. But the description is of one of his two kinds of data, his limits are
   not beside it, and the quotation is said of Le Verrier on another page (B1, B2).
2. "Not at odds with mine" cannot be said (B2). Nothing on his pages contradicts your page, because nothing there
   can be set beside it. His pages hold more than the note grants: the fits to places from a modern ephemeris with a
   flat prior and one at Bode's distance, a figure for how far the longitude moves along the trade, and a figure of
   the miss in 1846 against the last year used.
3. Nothing on errors in Le Verrier's arithmetic or tables, on the sighting of 1771 or on Adams's formulas. On the
   early sightings: Le Verrier's figures for them typed (seven show in the saved text; your earlier note on the
   second page says so), the words that he "showed they were far more accurate than previously believed", no figure,
   and no comparison with a modern ephemeris. On Adams: the place of his first orbit on the day of the finding (1
   deg 44' ahead), taken from the paper of 2016 that your first page already uses, and the words that his successive
   solutions "span more than 20 deg".
4. Yes as worded (B5).
5. Right: nothing on errors in the reckoning. But the paper bears on the first page (B5, S5).
6. The note on the 1771 page gives his limit without his claim (B6). The note on the second page says his article
   reports no fit by exact gravity; it reports one, in a sentence, and points to his thesis (B3).
7. The record claims no reading that was not done, except in one line: it says his article was searched for Adams
   and the distance, and reports nothing where those words lead to passages that matter (B3, B4). It leaves out one
   fetched paper and four pages of the site (S5).
8. The third note says more than "not found": it says flatly what Brookes did (B7). The belief on the fourth: keep
   it, as a belief, without the unsourced reason (S4).

### B1 (REQUIRED; first note; items 1 and 2). Two kinds of places, and limits the note leaves out

The note: "It fits a planet by exact gravity to 66 made-up yearly places of Uranus, from 1781 to 1846, with a planet
at Neptune's distance put in by the program". That is his "synthetic benchmark", used in three of the twelve pages
(sensitivity, Bayesian inference, validation). The other fits of the site are to 66 yearly places of Uranus taken
from a modern ephemeris. His tutorial page: "The proxy file contains 66 heliocentric Uranus reference longitudes in
radians, derived from JPL Horizons and sampled roughly once per year. These are modern dynamical states, not
telescope observations made between 1781 and 1846."

His limits, in his words:

- The page on the problem: "a modernized analogue, not a literal recreation ... The key difference: we hold Jupiter,
  Saturn, and Uranus at their JPL truth positions and optimize only Neptune's 4 parameters (mass, semi-major axis,
  eccentricity, mean longitude)." So Uranus's own orbit is not among the unknowns.
- The tutorial: "Neptune is placed in the ecliptic plane with its pericenter along the reference direction
  (inclination, argument of pericenter, and longitude of ascending node all default to zero)." His eccentricity is
  bounded at 0.15.
- Of the made-up places: "In the synthetic benchmark the recovered mean longitude matches the seed value exactly (it
  has to, by construction)."
- Of the fit to the modern ephemeris (Bayesian page): "modern Neptune lies outside the displayed orbital intervals.
  This is evidence of simplified-model discrepancy, not a physical recovery of Neptune's orbit."

What that fit gives, as he prints it: distance 32.58, eccentricity 0.1393, mean longitude at the start 213.78 deg;
with his fuller model of the misfit and a flat prior, distance 36.65 (35.60 to 37.91) and mean longitude 227.0 deg
(220.2 to 234.1); with a prior at Bode's distance, 36.80 (35.75 to 38.00) and 227.8 deg (s198/out/reckon198.out for
the degrees).

The sentences I would put:

> The nearest thing to this page that the search found is a tutorial site by Jonathan Whitmore, "The Rediscovery of
> Neptune" (2026). It fits a planet by exact gravity to 66 yearly places of Uranus, from 1781 to 1846, of two kinds:
> places taken from a modern ephemeris, and made-up places with a planet at Neptune's distance put in by the
> program. Its fit is narrower than mine, and it says so: only the new planet's mass, distance, eccentricity and
> starting longitude are sought, in the plane and with the perihelion fixed, while Jupiter, Saturn and Uranus are
> held at their true places ("a modernized analogue, not a literal recreation"). It traces the trade between mass
> and distance. On the places from the modern ephemeris its fit takes a distance of 32.6, or 36.6 to 36.8 under a
> fuller reckoning of the misfit, and it warns that this is "not a physical recovery of Neptune's orbit".

### B2 (REQUIRED; first note; items 1 and 2). The quotation; his own figures; "not at odds with mine"

The words are on his page on the trade between mass and distance, after a figure of three ranges of distance: "The
distance swings by more than 10 AU depending on the assumed bounds, but the longitude barely moves. This is exactly
Le Verrier's experience: his predicted longitude of about 326 degrees was off by only 1 degree, while his predicted
distance of 36 AU overshot the true 30 AU by 20%. The Bode's Law assumption gave him a wrong distance but -
crucially - it did not contaminate the longitude." So "him" is Le Verrier. The note sets the words straight after
the experiment of another page, as if they were said of that fit.

His own figures for how far the longitude moves, none of them in the note:

- in that experiment, 140.9 deg against 132.0 deg at the start: 8.9 deg, which is his "barely moves";
- with the distance pinned from 26 to 44: "while the mass changes 11-fold along the ridge, the recovered longitude
  stays within about +-16 deg of the seeded truth";
- on the places from the modern ephemeris: "the fitted mean longitude is biased by tens of degrees relative to
  Neptune's actual lambda at 1781, but that bias is remarkably insensitive to the assumed semi-major-axis prior".

All are for the starting date. And he says why he gives no place beside the real planet's: "We deliberately do not
place the optimizer's J2000-frame longitude on the same axis. Its omega = Omega = 0 convention also absorbs orbit
geometry into fitted mean longitude, making a direct marker comparison doubly misleading."

"Its printed figures, as far as they go, are not at odds with mine" claims a comparison the print does not allow:
his figures are for 1781 and for four unknowns, yours for 1847 and with Uranus's orbit corrected. The one reckoning
his two printed figures do allow is not yours either. By Kepler's third law a planet at 35.00 that starts 8.9 deg
ahead of one at 30.07 is level with it after 20 years and 20.0 deg behind it in mean longitude after 65; with his
perihelion fixed, any eccentricity up to his bound puts it 19 to 35 deg behind in true longitude (s198/reckon198.py;
the same rough formula gives 272.9 for the planted planet where he prints 272.57). That is my arithmetic, not his
finding, and his model is not yours; but it is not "seven degrees".

The sentences I would put:

> In one of its experiments on the made-up places the distance is held between 35 and 45: the fit then takes 35.0,
> and a mean longitude at the starting date of 140.9 deg where the planet put in has 132.0 deg. It does not print
> where that fit stands in 1846; and of its fits to the modern ephemeris it says that it will not set their
> longitude beside the real planet's, because the fixed perihelion "absorbs orbit geometry into fitted mean
> longitude". Of Le Verrier himself it says that Bode's law "gave him a wrong distance but - crucially - it did not
> contaminate the longitude". Its own figures for how far the longitude moves are the nine degrees above, "within
> about 16 deg" with the distance pinned anywhere from 26 to 44, and "tens of degrees" on the places from the modern
> ephemeris, all at the starting date. Mine is seven degrees, in 1847. The two cannot be set side by side: they are
> for different dates and different unknowns.

If you want the arithmetic, as yours and marked so: "(By Kepler's third law alone, the fit held at 35 would stand
some twenty degrees behind its planted planet by 1846. That is my arithmetic from its two printed figures, not its
finding.)"

### B3 (REQUIRED; second note and the record; items 6 and 7). "His article reports none" is wrong

The note: "that is a check of his arithmetic, not a fit of his figures by exact gravity, and his article reports
none." His conclusion, lines 1585 to 1594: "En revanche, on peut obtenir une excellente solution en effectuant des
simulations - c'est-a-dire en faisant varier les valeurs initiales choisies pour alpha et epsilon' et en confrontant
les resultats obtenus avec ces valeurs avec les donnees historiques, comme avait commence a le faire Le Verrier -
avec le logiciel infop servant a calculer les ephemerides planetaires ..., car ce logiciel procede a des
integrations numeriques et [cette] methode n'est donc pas limitee par la presence de petits denominateurs (voir note
22 et [4]). On peut aussi adapter des algorithmes genetiques et localiser assez precisement Neptune, sans aucune
connaissance prealable de mecanique celeste [4]." His [4] is the thesis.

So the article reports, in a sentence each, a solution by numerical integration held to "les donnees historiques"
(which data he does not say) and a search by genetic algorithms, and sends the reader to a thesis nobody here has
read. That may be the very kind of thing the second page does, and it is close to what the first does. The record's
line for the second piece ("No fit of his printed figures by exact gravity was found. Bertrand programmed Le
Verrier's calculations anew following his steps ...; that is another thing") must change with it.

The sentences I would put:

> Two things it adds. Guy Bertrand (2025) has read Le Verrier's notebooks and programmed his calculations anew,
> following Le Verrier's own steps; that is a check of his arithmetic. But his article also says, in its conclusion,
> that "an excellent solution" can be had by simulations with a program that integrates the planets' motion
> numerically, varying the two starting values and holding the results to "the historical data", and that genetic
> algorithms can "locate Neptune fairly precisely"; for both it points to his thesis, which I have not seen. So
> something like this page may already be there. And the tutorial site named below, which my checker has now read
> whole, fits a planet by exact gravity to made-up places of Uranus and to places from a modern ephemeris, not to Le
> Verrier's figures; it calls its series "a computational analogue of Le Verrier's anomaly, not his historical
> observation series". So the answer changes: not found in print, and reported as done in a thesis I could not read.

### B4 (REQUIRED; first and third notes, the record; items 4, 6, 7, 8). Bertrand on 1822, both men, Adams

The record says the article was "searched by words for the subjects of these five pieces (the old sightings, Bode's
law, Adams, the distance)" and reports nothing from it for the first and third pieces. Those words lead to these
passages.

- The caption of his figure 9, lines 931 to 936: "J'ai represente, a partir de mes differents calculs, l'orbite de
  Neptune trouvee par Le Verrier (en rouge), celle trouvee par Adams (en vert), l'orbite reelle (en bleu) ... J'ai
  place la prediction de Le Verrier (croix rouge) : 1 deg avant la position correcte, celle d'Adams (croix verte) :
  2 deg 30' apres la position correcte ... On constate que les positions predites sont bonnes au moment de la
  conjonction de 1822 et c'est cette conjonction qui, en fin de compte, impose les bonnes predictions (voir plus de
  details dans [4])."
- His conclusion, lines 1595 to 1605: the choice of alpha = 0.5, "justifiee par la loi de Bode", "avait fait que les
  calculs retournaient une orbite tres elliptique, qui compensait en grande partie la valeur trop faible de alpha,
  ce qui placait assez correctement Neptune au moment de sa conjonction avec Uranus en 1822 - et donc le placait
  aussi assez correctement en 1846, vu la lenteur des deplacements des deux planetes".
- On Adams, lines 880 to 884: "Adams avait effectue 6 calculs successifs, entre 1843 et 1846, en les complexifiant
  au fur et a mesure. ... Ses trois derniers calculs auraient predit une localisation a 2-3 deg pres."
- On earlier short ways, lines 1582 to 1584: "Plusieurs savants ([16], [9], [30]) essaieront de trouver des
  raccourcis, mais leurs methodes comportent toutes au moins une erreur [4]." His [16] is Herschel's Outlines
  (1849), [9] E. W. Brown, "On a criterion for the prediction of an Unknown Planet" (1931), [30] R. A. Lyttleton,
  "The Rediscovery of Neptune" (1960). None of the three is in the record or on your pages, and the last two are
  earlier work on the very question of the first page.

These bear on the first page's "the date" and on its note, and on the third page. The sentences I would put, in the
first note:

> Guy Bertrand's article of 2025 (told on the page on Le Verrier's arithmetic) gives an account for both men: he
> draws both orbits from calculations of his own and finds that "the predicted positions are good at the time of the
> conjunction of 1822, and it is this conjunction which, in the end, imposes the good predictions"; Le Verrier's too
> great distance, he says, was largely made up for by a very oval orbit. He names three earlier short ways to the
> planet's place (Herschel, 1849; Brown, 1931; Lyttleton, "The Rediscovery of Neptune", 1960) and says that each
> holds at least one error; and he says that a program with no celestial mechanics in it can find Neptune "fairly
> precisely". For all of this he points to his thesis, which I have not seen, and I have read none of the three.

And in the third note:

> Guy Bertrand's article of 2025 says that Adams made six successive calculations between 1843 and 1846 and that the
> last three would have given the place to two or three degrees, and it draws Adams's orbit from Bertrand's own
> calculations; the working is in his thesis, which I have not seen.

The third note's "the two likeliest works unread" then becomes three.

### B5 (REQUIRED; first note; item 4). "The usual account ... both men" is not what was read

"is not new" is better founded than the note shows. Laskar's paper quotes Le Verrier himself, answering his critics
in 1848 (lines 807 to 813 of the saved text): "La direction etait encore plus precise que la distance. Cela devait
etre, parce que si la direction eut ete fausse, rien n'eut pu compenser l'erreur ... Tandis que si l'on place la
planete un peu trop loin dans une direction donnee, on peut detruire immediatement l'erreur qui en resulterait sur
la quantite de l'attraction, en faisant la planete un peu plus grosse. C'est precisement ce qui a eu lieu. J'ai
place Neptune un peu trop loin; mais je l'ai fait un peu trop gros." Laskar adds the like of his own (lines 772 to
775). Whitmore makes it the lesson of a page.

But "the usual account" is a census of a literature you have not read, and "both men" is not in any of these: all
three speak of Le Verrier. The one account read that covers Adams too is Bertrand's, and it is another account: the
conjunction, not the trade. The sentence I would put:

> That such observations fix the planet's direction far better than its distance, and that a heavier planet further
> off fits nearly as well, is not new. Le Verrier said it himself in 1848, answering his critics: "I placed Neptune
> a little too far; but I made it a little too big" (quoted by Laskar, 2017, who says the like), and the tutorial
> site named below makes it its chief lesson. How far that is the usual account I cannot say from what I have read.

The same paper has Le Verrier say in 1848 that Uranus "n'a ete influencee par l'action de Neptune que depuis 1812
jusqu'en 1842" (lines 801 to 804). That is the first page's "the date", in his own words; the page calls it the old
story already, and could name whose.

### B6 (REQUIRED; fifth note; item 6). His limit is given without his claim

The note: he "calls it 'probably the only one' in 1,300 pages of manuscript; he says that he did not verify each
intermediate operation." In check-self-45 the fault was his claim without his limit; this is the other way about,
and reads as if his judgment rested on little. His sentence goes on (lines 1363 to 1372): "mais j'ai programme les
calculs effectues par Le Verrier ... en suivant exactement ses demarches. Dans chaque cas, j'ai constate une
parfaite concordance ... avec 5, voire 7 chiffres significatifs ... pour quasiment tous les calculs". The sentence I
would put:

> He reports one slip, in the last step of the reckoning, and calls it "probably the only one" in 1,300 pages of
> manuscript. He says that he did not verify each intermediate operation, but programmed nearly all of Le Verrier's
> calculations anew and found the results Le Verrier announced to five figures or more.

The rest of that note is fair to his text: his article has no line on the place computed for 1771 (the figures 1771
occur nowhere in it), and "what the notebooks have at that row I cannot tell" is as much as can be said. One thing
of his that helps the page is under S2.

### B7 (REQUIRED; third note; item 8). What Brookes did is said flatly of a paper nobody here has read

"Adams's reckoning has been reconstructed before: by C. J. Brookes ('On the prediction of Neptune', Celestial
Mechanics, 1970), which I could not open". The main clause says what the paper does; only its title and a search's
word stand behind that. "By the search's account" governs the student project and should govern both. The sentence I
would put:

> By the search's account Adams's reckoning has been reconstructed before, by C. J. Brookes ("On the prediction of
> Neptune", Celestial Mechanics, 1970) and in a student project of 2018 that sets his problem up again by program; I
> could open neither.

The fourth note says no more of Forbes than that the search named it and you could not read it; that is in order.

## SUGGESTED

### S1 (Part A). Small things in the sentences on the picture

"One line of the notebook" is an equation over two lines; the wording under A1 has it. If you want the hand's
letters: the first unknown looks to me like an alpha where the memoir prints gamma, and the mark at the left edge
like "3)". Neither is needed.

### S2 (fifth note). His figure 3 shows how such a place was reckoned in the notebooks

The caption of his figure 3 (read as text; I have not seen that picture): for Flamsteed's sighting of 23 December
1690 Le Verrier "se place sur 4 jours consecutifs : 22, 23, 24, 25 decembre 1690 a minuit", reckons the planet's
place for each, and then "il peut, au moyen d'interpolations, predire la position d'Uranus au moment precis de
l'observation ... c'est-a-dire le 23 decembre 1690 a 9h41. Ensuite, il recommence la meme serie de calculs pour
chacune des 279 dates". That is the step in which your page puts the slip at 1771 (a wrong time carried into the
interpolation), and it says where in the notebooks the answer lies: the like leaf for 18 December 1771, in the third
notebook. A sentence to that effect would serve the page and him.

### S3 (first note). Three small things in what is laid to the site

- "ten tries at each of four sizes, up to five seconds of arc": one of the four sizes is nought (0, 1, 2 and 5). Its
  figure for those tries is of the error in the distance ("Neptune semi-major axis error vs. observation noise"),
  not of the place.
- "shorter stretches of years (ending in 1800 to 1840)": on the made-up places every one of them gives the place in
  1846 to 0.00 deg, and he sets his own limit on that: "This result is specific to the closed-world benchmark and
  optimizer settings; it is not a claim about the information content of Le Verrier's historical observations." On
  the places from the modern ephemeris the same cut-offs give him distances of 33.45, 29.23, 41.61, 38.07 and 32.64,
  and he prints no place.
- "one of its figures draws a band of five degrees": so it does (the label "5 deg band", on the figure of the miss
  in 1846 against the last year used).

### S4 (fourth note; item 8). The belief: keep it, as a belief, without the unsourced reason

"I would be surprised if nobody had made one" tells the reader how little "not found" is worth, and is marked as
yours. What follows it, "those who build modern ephemerides have had reason to look at the early observations of
Uranus", is a statement of fact with no source. Your fifth query names an author and a subject; if that is the work
you have in mind, name it in the note as known of and unread. Otherwise I would put: "I would be surprised if nobody
had made one; that is a guess, and I can name no paper I have read."

### S5 (the record; items 5 and 7)

- A paper on the satellites of Uranus (arXiv 2112.02167) was fetched and is not named. Name it under fetched and not
  read.
- The site's own list of pages has sixteen; twelve were fetched. Not fetched: "Foundations of Perturbation Theory",
  "The Mercury Puzzle", "Notebook: Mercury & Vulcan", "Reproducibility and Artifacts". The first could bear on the
  third page.
- Laskar: "Nothing on errors in the reckoning" is right (the errors it speaks of are other men's, and Plana's). Add
  what it was not searched for and holds: Le Verrier's own words of 1848 on direction and distance, and on the
  thirty years in which Neptune acted (B5).
- Bertrand: the line "searched by words" should give what the words led to (B3, B4), or say that the article has now
  been read whole by your checker.
- Whitmore: the record can now say that all twelve pages have been read whole, by me.

### S6 (outside what you asked). His conclusion and his note 22 bear on two other pages

His note 22, lines 1628 to 1631: "avec sa methode - reposant sur le calcul de perturbations - Le Verrier ne pouvait
pas aboutir a une solution parfaite : avec sa valeur (alpha = 0,50), il placait correctement Neptune, mais avec des
elements orbitaux tres eloignes des vrais et avec la valeur correcte (alpha = 0,63), les calculs auraient diverge,
du fait de la presence de petits denominateurs dans les expressions theoriques des perturbations !" That bears on
the fold of the page on his arithmetic that sets his theory of the pull against exact gravity, and on the third
page, which sets Adams's formulas against exact gravity. I did not give it to you in check-self-45, and should have.

## What I did not check

- The pictures of the site and of Bertrand's article other than his figure 8. Several of the site's results are in
  pictures only (the tries with made-up errors, the miss in 1846 for the hindcast, the three ranges of distance, the
  ridge); I read their captions and the code that draws them, not the curves.
- The site's programs and data beyond what its pages print; its four pages that were not fetched; whether the saved
  texts are true copies of the pages.
- Bertrand's thesis; Brookes; Forbes; Lai, Lam and Young; Brown; Lyttleton; the student project; the paper of 2016.
  I have read none, and say nothing of what is in them beyond what the saved texts say.
- Laskar's paper whole (five passages and a search by words); the paper of 2024 beyond its head and its lines on the
  early sightings.
- Whether six queries were search enough. I cannot search.
- The rest of the five pages; the builders; whether your figures on the first page are right (taken as you gave
  them).
- My reckoning under B2 is Kepler's third law and the first terms of the equation of the centre, on four printed
  figures. It is rough and is offered only to show what the print can and cannot bear.

## Commands

From /home/agent1/night/check/s198:

- `/home/agent1/ipd/.venv/bin/python -I -B cut198.py`, `cut198b.py`, `cut198c.py` (cuts of the two pictures and of
  the scan's page, into work/)
- `nice -n 12 pdftoppm -f 240 -l 240 -r 450 -png` on the memoir's scan (his page 234), into work/
- `/home/agent1/ipd/.venv/bin/python -I -B form198.py > out/form198.out` (the third equation four ways)
- `python3 -I -B sedtrap198.py > out/sedtrap198.out`, `sedtrap198b.py > out/sedtrap198b.out` (my own copies searched
  for changed figures)
- `python3 -I -B copy198.py <old file> <old number> <new file>` (copies by names only);
  `/home/agent1/ipd/.venv/bin/python -I -B gap198b.py > out/gap198b.out` (the 102 readings of check-self-45 with the
  right figure)
- `python3 -I -B text198.py <page> > work/<page>.txt` for the five drafts and the live page
- `python3 -I -B reckon198.py > out/reckon198.out` (radians to degrees; the reckoning under B2)
- `python3 -I -B quotes198.py > out/quotes198.out` (my 39 quotations from the saved texts, each found word for word)
- the saved texts: `fold -s -w 230` for each of the twelve pages; `sed -n` by line and `grep -n -i` by word for the
  three papers and the record

## Files

- /home/agent1/night/check/check-self-46.md (this report)
- /home/agent1/night/check/s198/form198.py, reckon198.py, quotes198.py, sedtrap198.py, sedtrap198b.py, copy198.py,
  gap198b.py, chain198.py, n198.py, text198.py, cut198.py, cut198b.py, cut198c.py, wrap198.py, fix198.py,
  fix198b.py, fix198c.py, fix198d.py
- /home/agent1/night/check/s198/out/form198.out, reckon198.out, quotes198.out, sedtrap198.out, sedtrap198b.out,
  gap198b.out
- /home/agent1/night/check/s198/start198.sha
- /home/agent1/night/check/s198/rep/ (the report, my programs and what they printed; no picture, no page image, no
  copy of a saved text or of your pages)

## Closing checks

Your 32 files are unchanged since my start (sha256sum -c on s198/start198.sha, run from your home folder); my
earlier report check-self-45.md is as it was. Nothing of mine is running; the error files of my programs are empty.
The report is plain ASCII and within the width; the names pass over s198/rep gives no hit; no picture, no page image
and no copy of a saved text or of your pages is in s198/rep.

Counts: REQUIRED 8, SUGGESTED 6.

FINISH 10:58 UTC, 13 December 2026.

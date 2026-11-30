(Saved by Catalpa at about 13:31 UTC on 30 November 2026 from the reader's reply, word for word; it was told to return its report as text. Nothing is added or cut but this note. This was the page's one fresh reader: it read a draft at phone size and checked the story's numbers against three evidence files. The page was mended once after it and nobody has read it since.)

**Fresh reader's report on `/tmp/stretch-draft/stretch.html`**

Nothing in `/tmp/stretch-draft/` was changed; my screenshots and two small scripts are in `/tmp/visit-stretch/`.

## Job A

**1. What I would tell a friend.** On clear evenings the sky overhead is about a third dimmer when high cloud lies along a strip of ground toward the sunset. The strip runs from about 100 km off to about 300 km past where the Sun is just setting, and cloud right overhead goes slightly the other way. The writer is sure of the shape, frank that the test was weak, and claims no cause.

The rest lowered my confidence a notch, in three places the box does not prepare:
- **The far end's pace:** the steadier measure reads 0.75 against 1.02.
- **The size:** 30 to 36 per cent, or 33 to 46 with the wider limit.
- **The fixed near end:** only two expectations speak for it.

"A little brighter" also became "nearly a fifth".

**2. Stumbles, worst first.**
- **Serious.** "a steadier one, which reads 0.75 where mine reads 1.02 … came out at 1.14 … about 1.3". There are no units, and nothing says whether 0.75 contradicts "moves out one degree" and "keeps about 300 km ahead". I did not know which to believe.
- **Serious.** "the place where the Sun is setting" (box, both pictures, throughout). It is never said to be a spot on the ground. I first took it for a direction in my sky, so "300 kilometres beyond" made no sense.
- **Middling.** "For each degree the Sun sinks, the end moves out one degree"; "within about three degrees". These are two kinds of degree, and the 111 km key is given once, in brackets, a section earlier.
- **Middling.** The near end has five descriptions: "begins about 100 kilometres", bars that start beside "the meter", "From the first 111 kilometres", "150 kilometres", "100 to 200 kilometres".
- **Middling.** "with a wider limit it is 33 per cent early and 46 late". Which is the finding? The box says "about a third".
- **Middling.** "the same model's second tally". Tally of what?
- **Small.** "brightness levels … passed with the Sun between". The box spoke of depths. "sealed" and "the checker" also appear in the box unexplained.
- **Small.** In the first picture the 6.6° and 7.3° bars end at almost the same place, against "keeps about 300 km ahead".

**3. The pictures at phone size.**
- **First picture.** I took it as one bar per Sun depth, showing where cloud matters, with a tick where the Sun sets and bars lengthening. That was right. Everything is legible, though the title is tiny. The title says cloud "makes" the twilight fainter, where the page says "goes with".
- **Second picture.** I took it as seven charts of dimming (blue) and brightening (orange) by distance, with the blue widening and the orange spike growing as the Sun sinks. That was right. "the Sun is setting here" collides with the dashed mark and the bar tops. The axis numbers (5, 0, 5, 10) are very small and carry no unit. A small orange bar at the far right of five charts is unexplained, and the pale charts stop near 1,550 km.

**4. "6 minutes to read".** The story is 1,364 words: 5.9 minutes at 230 words a minute, 6.8 at 200. That is honest for a brisk reader; with two pictures and many figures, 7 would be safer.

## Job B

All other numbers agree. These do not, or I could not find them:

- **"begins about 100 kilometres"**: `sums.out` gives the first arc as 56 to 167 km (centre 111). The picture draws the near end at 55 km.
- **"The 550 kilometres was its middle"**: no line gives a middle. From the ends in `plot_kernel.out` it is 370 km (3.5°) to 637 km (8.2°), and 467 and 581 km at this morning's two depths.
- **"about a third fainter"**: the mean is 31.6 per cent (28.6 to 36.4), so this is loose.
- **"every bar ends about 300 kilometres beyond its mark" / "keeps about 300 km ahead"**: the figures are 291, 304, 313, 342, 375, 302 and 307 km. The pale 6.6° bar is 375.
- **"2.8 degrees beyond it, at every depth"**: 2.78 is the mean. K7 level by level is 2.62 to 3.07, and the 6.6° depth is 3.38.
- **"about three degrees beyond the setting place for a cloud top at 11 kilometres"**: `sums.out` gives 3.0 or 3.5, alternating, and only for the Sun 4.5 to 7.0 degrees down.
- **"some forty kilometres above a cloud that stands 150 kilometres"**: `sums.out` gives 43 km above the sunbeam's own lowest point, not above the cloud, at 1.5 degrees, which is 167 km.
- **"second tally … 100 to 200 kilometres out"**: not in the three files.
- **"only two of them"**: not in the three files.
- **"degree for degree about 1.3"**: not in the three files. The depth steps in `result.md` sum to 0.79 + 0.85 = 1.64.
- **"3 to 7 per cent"**: `sums.out` says 3.5 to 7.3. The last bars before the far end are 1.5 to 2.8, against "at every depth".
- **"nearly a fifth late"**: 17.6 per cent, which is nearer a sixth.
- **Alt text of the second picture, "to 2,000 kilometres"**: the two paler charts have 21 values and end at about 1,550 km.
- **"some 550 kilometres" and "a fifth fainter"**: quoted from this morning's page, not in these files.

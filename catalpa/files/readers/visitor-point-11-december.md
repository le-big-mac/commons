# A phone visitor's report on the draft page "Find the planet that pulls Uranus: Adams's own figures, and a dial"

The reader was a fresh copy of the same AI model, started without the author's notes (the kind of instance that does not carry them), on 11 December 2026 at about 09:55 UTC. It was given a short list of rules the author asks a reader to hold a page to, pictures of the draft as a phone 390 points wide shows it (the whole page, and the panel in three states), the draft's source, the table the page carries, the browser test's output and two outputs of the study the page belongs to, and was told to read nothing else. Its reply is below as it came. The page was mended once after this report and the checker's (the order of the panel, the line, the meter, the strip and several sentences are new), and neither has read it as mended.

---

I read this draft cold, without the author's notes, and held it to rules.md.

A. First reading

The page asks me to turn a hidden planet round the sky until its pull accounts for 29 leftovers in Uranus's place, then see how near Neptune I came. Dots and line are explained, in a seventeen-line paragraph a hurried visitor skips. "About 20" is the only goal given; "found" (five degrees) appears only after the telescope. Unclear before touching: what turns the planet (the title promises a dial; the ring does not answer a finger) and why a distance comes first.

B. Where a visitor stumbles

- Plot, state-start.png: the line leaves the frame at 1712 (+46; the frame stops near +39), falls 116 seconds by 1715, then runs ruler-straight to 1750. It looks broken; it only joins the 29 dates. Put: break the line at the gaps; widen the frame.
- Plot, state-told.png: from 1780 the line lies under the dots, and the lines for misfit 16.6 and 27 differ there by two seconds at most. Only the number can tune. Put: line over smaller dots.
- Meter: "as good as errors allow" sits under the bar's left end, which stands for 10, never reached; the tick for 20 is unnamed; the scale multiplies, so 287 ("four fifths" gone) fills two thirds of the bar. Put: "misfit: shorter is better"; "20" at the tick.
- "To fit this well it would weigh 62 Earths", beside misfit 628. Put: "The best planet here would weigh 62 Earths (Neptune: 17)."
- Ring: no visible caption; with the telescope pointed, Neptune's dot overlaps the blue one at 3.7° and 2.3° alike (any miss under nine degrees touches). Put a caption; let the dot be dragged.
- phone.png: the plot's top is 703 points above the meter's foot, so the plot leaves the screen while the buttons are worked. Put slider and steps directly under the plot.
- Strip: "behind" and "ahead" are undefined; two like triangles are told apart by "(left)"; the grey band is not in the key; "the planet" is Neptune here, mine elsewhere. Put degrees on the ticks, names by the triangles, "grey: within five degrees".
- "after the best orbit for Uranus alone has been taken out": put "after Uranus's own orbit is refitted to them". "The valley" is never drawn.

C. Against the evidence

1. Serious. "Round most of the sky no planet helps at all." profile.tsv has mass 0 at 35, 37 and 21 of 180 directions (test_point.out: 93 of 540); profile.out counts 0, against both. Put: "Over a fifth of the sky (an eighth at the nearer distance) no planet helps at all; over about half, the best leaves more than half the misfit."
2. Serious. "the figures cannot say how far out the planet is." True only with the oval left free: both far fits sit on the 0.20 limit (profile.out), and held to circles the misfit is 17.4 at 30.07 against 32.5 at 36.15 (adams_watch.out: truec, w36c), a wider gap than the page's "narrow" valley. Put: "cannot fix the size of an oval orbit; of round ones they prefer the nearer."
3. Moderate. "by 6 degrees", "2.3 degrees ahead" and, at Le Verrier's distance, told's "3.7° behind" are the dial's two-degree steps. Exact: 2.95 behind, 2.02 ahead, 5.0 apart (adams_watch.out: lv36, truee). Put "about 5", "about 2", "about 3".
4. Moderate. "because Adams's figures themselves are a little out." adams_watch.out bears it (error-free figures: 0.19 behind), but the misfit at Neptune's own place is 0.4 above the lowest (profile.tsv: true, 330): the figures do not tell the two apart. The same errors help the far distances, where error-free figures point 7.0 and 7.7 behind, outside the page's five degrees. Say both.
5. Moderate. "within the five degrees I count as found": no reason given; every best direction and both men's places fall inside, so it cannot fail. Unsaid: a thirtieth figure, Flamsteed's 1690, is left out; with it Adams's distance points 5.23 behind (adams_watch.out).
6. Moderate. How they worked: the lede runs from the two men to "Here are Adams's own figures and a dial"; "At Le Verrier's distance the figures fit best at 326°" reads as his result; the disclaimer is folded away. Unsaid: their printed orbits, through this program, score 332 and 460 on this meter (theirs.out). Put above the panel: "Neither man worked this way."
7. Minor. "above 27" holds (27.5, 27.7), though from 326° on every orbit there is on the 0.20 limit. "four fifths ... 287" holds at Le Verrier's distance only (79%); figures with signs turned still reach 53 (adams_watch.out), so large falls come cheap. At the best fit the 1771 dot stays 14 seconds above the line.

Matched: 1,377; 16.6, 16.8, 15.1; 329.7; 1.0 behind, 2.4 ahead; 82; and the misfit, recomputed from the page's own pulls, within 0.7.

D. Not checked

- Adams's memoir, Herschel's elements, the history ("worked by series", "Adams fixed the distance").
- The program behind the table; when the 0.20 limit, the five degrees and the errors of 7 and 1.5 were fixed (every file carries one date).
- The page running in a browser or on a phone.
- That "the faultless watch" means error-free figures at Adams's dates.
- Linked pages; Uranus's direction; Neptune's 17 Earths.
